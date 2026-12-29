"""Pytest entry point for one checked-out pilot repository, with durable evidence."""

import importlib
import json
import os
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

import batch
import pytest
import scenarios
from decouple import RepositoryEnv
from evidence import Evidence
from openai import APIError, OpenAI
from render import markdown

PILOT = Path(os.environ["PILOT_REPO"]).resolve()
SUITE = PILOT.name.removeprefix("pilot-openai-")
SUITE = os.getenv("PILOT_SUITE", SUITE)
TARGET = Path(os.getenv("PILOT_EVIDENCE", "verification-results")).resolve()
MODULE_DIR = PILOT if SUITE == "llm" else PILOT / "src"
sys.path.insert(0, str(MODULE_DIR))


def revision(path):
    return subprocess.check_output(
        ["git", "-C", str(path), "rev-parse", "HEAD"], text=True
    ).strip()


@pytest.fixture(scope="session")
def key():
    value = os.getenv("OPENAI_API_KEY", "").strip()
    if not value and not os.getenv("GITHUB_ACTIONS"):
        env = (PILOT / "notebooks" if SUITE == "llm" else MODULE_DIR) / ".env"
        if env.is_file():
            value = RepositoryEnv(str(env)).data.get("OPENAI_API_KEY", "").strip()
    return (
        value
        if value not in {"DUMMY_REPLACE_ME", "REPLACE_WITH_YOUR_OPENAI_API_KEY"}
        else ""
    )


@pytest.fixture(scope="session")
def report(key):
    data = {
        "suite": SUITE,
        "source_commit": revision(PILOT),
        "harness_commit": revision(Path(__file__).parent),
        "environment": "github-actions" if os.getenv("GITHUB_ACTIONS") else "local",
        "run_id": os.getenv("GITHUB_RUN_ID"),
        "run_attempt": os.getenv("GITHUB_RUN_ATTEMPT"),
        "started_at": datetime.now(UTC).isoformat(),
        "cases": [
            {
                "id": f"{index:02}",
                "title": title,
                "status": "not run",
                "reason": "No result was recorded for this test.",
                "requests": [],
                "checks": [],
            }
            for index, title in enumerate(scenarios.CASES[SUITE], 1)
        ],
    }
    yield data
    data["finished_at"] = datetime.now(UTC).isoformat()
    encoded = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    rendered = markdown(data)
    if key and (key in encoded or key in rendered):
        pytest.fail("Credential detected in verification evidence.", pytrace=False)
    TARGET.mkdir(parents=True, exist_ok=True)
    (TARGET / "report.json").write_text(encoded, encoding="utf-8")
    (TARGET / "README.md").write_text(rendered, encoding="utf-8")
    if summary_path := os.getenv("GITHUB_STEP_SUMMARY"):
        with open(summary_path, "a", encoding="utf-8") as summary:
            summary.write(rendered)


@pytest.fixture(scope="session")
def client(key):
    if not key:
        yield None
        return
    with OpenAI(
        api_key=key, base_url="https://api.openai.com/v1", max_retries=0, timeout=90
    ) as sdk:
        yield sdk


@pytest.fixture(scope="session")
def fixtures():
    return importlib.import_module("verify_inference" if SUITE == "llm" else "report")


@pytest.fixture(scope="session")
def batch_result(client, report, fixtures):
    if SUITE == "batch-api" and client:
        metadata = report["batch"] = {}
        try:
            batch.prepare(client, fixtures, metadata)
        except APIError as error:
            metadata["error"] = error_fields(error)
        except (ValueError, OSError) as error:
            metadata["error"] = {"type": type(error).__name__}
        return metadata
    return {}


def error_fields(error):
    return {
        "type": type(error).__name__,
        "http_status": getattr(error, "status_code", None),
        "code": getattr(error, "code", None),
    }


def evaluate(number, client, fixtures, evidence, batch_result):
    if SUITE == "batch-api":
        if not batch_result.get("timeline") or batch_result.get("error"):
            evidence.check(
                "Batch submitted and collected", True, batch_result.get("error"), False
            )
        else:
            batch.assess(number, fixtures, evidence, batch_result)
    elif SUITE == "prompt-caching":
        scenarios.cache(number, client, fixtures, evidence)
    elif SUITE == "embeddings":
        scenarios.embeddings(number, client, fixtures, evidence)
    elif SUITE == "decisions-api":
        scenarios.decisions(number, client, fixtures, evidence)
    elif number == 1:
        notebook = json.loads((PILOT / "notebooks" / "main.ipynb").read_text())
        scenarios.streaming(client, notebook, evidence)
    else:
        scenarios.scheduling(client, fixtures, evidence)


def fixture_inputs(number, fixtures):
    if SUITE == "batch-api":
        return fixtures.preview(number)
    if SUITE == "prompt-caching":
        return list(fixtures.prompts(number))
    if SUITE == "embeddings":
        return fixtures.preview(number)
    if SUITE == "decisions-api":
        sample = fixtures.sample(number)
        return {"questions": sample.QUESTIONS, "examples": sample.EXAMPLES}
    if number == 2:
        return fixtures.PROMPT
    notebook = json.loads((PILOT / "notebooks" / "main.ipynb").read_text())
    return "".join(notebook["cells"][2]["source"])


@pytest.mark.parametrize(
    "number", range(1, len(scenarios.CASES[SUITE]) + 1), ids=scenarios.CASES[SUITE]
)
def test_live_scenario(number, report, client, fixtures, batch_result):
    item = report["cases"][number - 1]
    item["fixture_input"] = fixture_inputs(number, fixtures)
    evidence = Evidence(item)
    if not client:
        item.update(
            status="not run", reason="OPENAI_API_KEY is missing or a placeholder."
        )
        pytest.fail(item["reason"], pytrace=False)
    item.update(status="failed", reason="Evaluation did not finish.")
    try:
        evaluate(number, client, fixtures, evidence, batch_result)
    except APIError as error:
        info = error_fields(error)
        item.update(reason=f"OpenAI API request failed: {info}", error=info)
        pytest.fail(item["reason"], pytrace=False)
    except Exception as error:
        item.update(reason=f"Scenario runner failed ({type(error).__name__}).")
        pytest.fail(item["reason"], pytrace=False)
    failed = [check["rule"] for check in item["checks"] if not check["passed"]]
    if not item["requests"]:
        failed.append("No model response was recorded.")
    if failed:
        item["reason"] = "; ".join(failed)
        pytest.fail(item["reason"], pytrace=False)
    item.update(status="passed", reason="All recorded checks passed.")
