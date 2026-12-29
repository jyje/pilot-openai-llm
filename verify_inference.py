"""Verify the OpenAI Responses API with a known answer and a reasoning summary."""

import json
import os
from pathlib import Path

from decouple import RepositoryEnv
from openai import APIError, OpenAI

MODEL = "gpt-6-luna"
PROMPT = (
    "Three jobs share one runner. A takes 3 minutes, B takes 5, and C takes 2. "
    "B must run after A, and C must finish by minute 4. Jobs cannot overlap, "
    "and the runner starts at minute 0. Find the only valid order and minimum finish time. "
    "Return a JSON object with order (an array of job names) and finish_minute (an integer)."
)
EXPECTED = {"order": ["C", "A", "B"], "finish_minute": 10}


def get_key():
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key and not os.getenv("GITHUB_ACTIONS"):
        env = Path(__file__).parent / "notebooks" / ".env"
        if env.is_file():
            key = RepositoryEnv(str(env)).data.get("OPENAI_API_KEY", "").strip()
    if not key or key in {"DUMMY_REPLACE_ME", "REPLACE_WITH_YOUR_OPENAI_API_KEY"}:
        raise SystemExit("Set OPENAI_API_KEY before running the live verification.")
    return key


def run_inference(client):
    response = client.responses.create(
        model=MODEL,
        input=PROMPT,
        reasoning={"effort": "medium", "summary": "auto"},
        text={"format": {"type": "json_object"}},
        max_output_tokens=1024,
        store=False,
    )
    summaries = [
        part.text.strip()
        for item in response.output
        if item.type == "reasoning"
        for part in item.summary
        if part.text.strip()
    ]
    try:
        answer = json.loads(response.output_text)
    except json.JSONDecodeError:
        answer = None

    return {
        "model": response.model,
        "status": response.status,
        "input": PROMPT,
        "reasoning_summary": summaries,
        "output": response.output_text,
        "expected": EXPECTED,
        "usage": response.usage.model_dump() if response.usage else None,
        "answer_matches": response.status == "completed" and answer == EXPECTED,
    }


def verify(client):
    attempts = []
    for _ in range(3):
        report = run_inference(client)
        attempts.append(
            {
                "status": report["status"],
                "has_summary": bool(report["reasoning_summary"]),
                "usage": report["usage"],
            }
        )
        if not report["answer_matches"] or report["reasoning_summary"]:
            break
    report["attempts"] = attempts
    report["passed"] = report["answer_matches"] and bool(report["reasoning_summary"])
    return report


def render(report):
    usage = report["usage"] or {}
    details = usage.get("output_tokens_details") or {}
    reasoning = (
        "\n\n".join(report["reasoning_summary"]) or "No summary returned by the API."
    )
    output = report["output"] or "No output returned by the API."
    sections = [
        ("Input", report["input"]),
        ("Reasoning summary", reasoning),
        ("Output", output),
        ("Expected output", json.dumps(report["expected"])),
    ]
    blocks = [
        "# OpenAI live inference verification",
        f"**{'PASS' if report['passed'] else 'FAIL'}** · `{report['model']}` · {report['status']}",
        f"Requests: {len(report['attempts'])}. The sections below show the final response.",
    ]
    for title, content in sections:
        literal = "\n".join(f"    {line}" for line in content.splitlines())
        blocks.append(f"## {title}\n\n{literal}")
    blocks.append(
        "## Token usage\n\n"
        "| Input | Reasoning | Output | Total |\n"
        "|---:|---:|---:|---:|\n"
        f"| {usage.get('input_tokens', '–')} | {details.get('reasoning_tokens', '–')} | "
        f"{usage.get('output_tokens', '–')} | {usage.get('total_tokens', '–')} |"
    )
    return "\n\n".join(blocks) + "\n"


def main():
    key = get_key()
    with OpenAI(
        api_key=key, base_url="https://api.openai.com/v1", max_retries=0, timeout=60
    ) as client:
        try:
            report = verify(client)
        except APIError as error:
            status = getattr(error, "status_code", None)
            raise SystemExit(
                f"OpenAI verification failed ({type(error).__name__}, HTTP {status})."
            ) from None

    serialized = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    markdown = render(report)
    if key in serialized or key in markdown:
        raise SystemExit("Credential detected in verification output.")
    print(markdown, end="")
    if summary := os.getenv("GITHUB_STEP_SUMMARY"):
        with open(summary, "a", encoding="utf-8") as file:
            file.write(markdown)
    if destination := os.getenv("INFERENCE_REPORT"):
        Path(destination).write_text(serialized, encoding="utf-8")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
