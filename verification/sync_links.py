"""Refresh current evidence links from successful, publicly published Actions runs."""

import argparse
import json
import os
import re
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

PILOTS = {
    "batch-api": ("Batch API", "batch-api-resumed"),
    "prompt-caching": ("Prompt Caching", "prompt-caching-followup"),
    "embeddings": ("Embeddings", "embeddings"),
    "decisions-api": ("Decisions API", "decisions-api"),
    "llm": ("LLM", "llm"),
}
OWNER = "jyje"
ROOT = f"https://github.com/{OWNER}"
LOCAL_BASELINE = f"{ROOT}/pilot-openai-llm/tree/verification/local-d5c9421"
LATEST = "verification:latest"
INDEX = "verification:index"


class GitHub:
    def __init__(self, repository, token):
        self.repository = repository
        self.token = token

    def read(self, repository, path, *, raw=False, missing=False):
        headers = {
            "Accept": "application/vnd.github.raw+json"
            if raw
            else "application/vnd.github+json",
            "User-Agent": "OpenAI-pilot-verification-link-sync",
            "X-GitHub-Api-Version": "2022-11-28",
        }
        if repository == self.repository and self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        request = Request(
            f"https://api.github.com/repos/{repository}/{path}", headers=headers
        )
        try:
            with urlopen(request, timeout=30) as response:
                body = response.read().decode("utf-8")
        except HTTPError as error:
            if error.code == 404 and missing:
                return None
            raise
        return body if raw else json.loads(body)


def report_url(slug, run):
    run_id, attempt = run
    return f"{ROOT}/pilot-openai-{slug}/tree/verification/{run_id}-{attempt}"


def actions_url(slug, run):
    run_id, attempt = run
    return f"{ROOT}/pilot-openai-{slug}/actions/runs/{run_id}/attempts/{attempt}"


def publication(api, slug, run, source_commit=None):
    run_id, attempt = run
    repository = f"{OWNER}/pilot-openai-{slug}"
    ref = urlencode({"ref": f"verification/{run_id}-{attempt}"})
    payload = api.read(
        repository, f"contents/report.json?{ref}", raw=True, missing=True
    )
    if payload is None:
        return None
    report = json.loads(payload)
    cases = report.get("cases") or []
    if (
        report.get("suite") != slug
        or report.get("environment") != "github-actions"
        or str(report.get("run_id")) != str(run_id)
        or str(report.get("run_attempt")) != str(attempt)
        or (source_commit and report.get("source_commit") != source_commit)
        or not cases
        or any(
            not re.fullmatch(r"[0-9]{2,}", case["id"])
            or not case.get("title")
            or case.get("status") != "passed"
            or not case.get("checks")
            or not all(check.get("passed") is True for check in case["checks"])
            for case in cases
        )
        or len({case["id"] for case in cases}) != len(cases)
    ):
        return None
    markdown = api.read(repository, f"contents/README.md?{ref}", raw=True, missing=True)
    if markdown is None or not all(
        f"## Case {case['id']}" in markdown.splitlines() for case in cases
    ):
        return None
    return cases


def find_current(text, slug):
    match = re.search(
        rf"{re.escape(ROOT)}/pilot-openai-{slug}/tree/verification/([0-9]+)-([0-9]+)\b",
        text,
    )
    if match:
        return tuple(map(int, match.groups()))
    return None


def latest_publication(api, slug, current=None):
    repository = f"{OWNER}/pilot-openai-{slug}"
    query = urlencode({"branch": "main", "status": "success", "per_page": 10})
    listing = api.read(
        repository, f"actions/workflows/live-verification.yml/runs?{query}"
    )
    for candidate in listing["workflow_runs"]:
        run = (candidate["id"], candidate["run_attempt"])
        if current and run < current:
            continue
        if candidate["conclusion"] != "success" or candidate["head_branch"] != "main":
            continue
        if cases := publication(api, slug, run, candidate["head_sha"]):
            return run, cases
    if current and (cases := publication(api, slug, current)):
        return current, cases
    raise ValueError(f"No successful published verification found for {slug}")


def block_bounds(text, name):
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError(f"Expected one managed block for {name}")
    left = text.index(start) + len(start)
    right = text.index(end)
    if left >= right:
        raise ValueError(f"Managed block markers are out of order for {name}")
    return left, right


def replace_block(text, name, content):
    left, right = block_bounds(text, name)
    return text[:left] + "\n" + content + "\n" + text[right:]


def current_in_block(text, block, slug):
    left, right = block_bounds(text, block)
    return find_current(text[left:right], slug)


def readme_links(slug, run, cases, korean):
    ci, report = actions_url(slug, run), report_url(slug, run)
    status = f"**{len(cases)}/{len(cases)}**"
    if korean:
        return f"{status} 사례 통과 · [최신 성공 CI]({ci}) · [공개 보고서]({report})"
    return f"{status} scenarios passed · [Latest successful CI]({ci}) · [Public report]({report})"


def table_text(value):
    replacements = str.maketrans(
        {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            "|": "&#124;",
            "[": "&#91;",
            "]": "&#93;",
            "`": "&#96;",
            "\\": "&#92;",
        }
    )
    return " ".join(value.split()).translate(replacements)


def index_links(publications):
    overview = ["| Pilot | Latest successful CI | Public report |", "|---|---|---|"]
    scenarios = [
        "| Pilot | Case | Scenario | CI | Evidence |",
        "|---|---:|---|---|---|",
    ]
    for slug, (label, local) in PILOTS.items():
        run, cases = publications[slug]
        ci, report = actions_url(slug, run), report_url(slug, run)
        overview.append(
            f"| {label} | [Actions]({ci}) | [Report]({report}) · [Local baseline]({LOCAL_BASELINE}/{local}) |"
        )
        for case in cases:
            number, title = case["id"], table_text(case["title"])
            scenarios.append(
                f"| {label} | {number} | {title} | Passed | [Evidence]({report}#case-{number}) |"
            )
    return "\n".join(overview + ["", "### Scenario results", ""] + scenarios)


def synchronize(api, root, slug):
    paths = [root / "README.md", root / "README-ko.md"]
    readmes = [path.read_text(encoding="utf-8") for path in paths]
    index = root / "verification" / "README.md" if slug == "llm" else None
    current = [run for text in readmes if (run := current_in_block(text, LATEST, slug))]
    if index:
        body = index.read_text(encoding="utf-8")
        if run := current_in_block(body, INDEX, slug):
            current.append(run)
    run, cases = latest_publication(api, slug, max(current, default=None))
    updated = {
        path: replace_block(text, LATEST, readme_links(slug, run, cases, korean=i == 1))
        for i, (path, text) in enumerate(zip(paths, readmes, strict=True))
    }
    if index:
        publications = {
            other: (run, cases)
            if other == slug
            else latest_publication(api, other, current_in_block(body, INDEX, other))
            for other in PILOTS
        }
        updated[index] = replace_block(body, INDEX, index_links(publications))
    for path, body in updated.items():
        if body != path.read_text(encoding="utf-8"):
            path.write_text(body, encoding="utf-8")
            print(f"Updated {path.relative_to(root)}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("slug", choices=PILOTS)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    repo = f"{OWNER}/pilot-openai-{args.slug}"
    token = os.getenv("GH_TOKEN") if os.getenv("GITHUB_REPOSITORY") == repo else None
    synchronize(GitHub(repo, token), args.root.resolve(), args.slug)


if __name__ == "__main__":
    main()
