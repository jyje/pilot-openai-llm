import json

import pytest
from sync_links import (
    INDEX,
    LATEST,
    current_in_block,
    index_links,
    latest_publication,
    readme_links,
    replace_block,
)


def candidate(run, attempt=1, conclusion="success"):
    return {
        "id": run,
        "run_attempt": attempt,
        "head_branch": "main",
        "head_sha": f"sha{run}",
        "conclusion": conclusion,
    }


class GitHubFixture:
    def __init__(self, runs, branches):
        self.runs = runs
        self.branches = branches

    def read(self, repo, path, *, raw=False, missing=False):
        if path.startswith("actions/"):
            return {"workflow_runs": self.runs}
        file, ref = path.split("?ref=verification%2F")
        if ref not in self.branches:
            return None
        slug = repo.split("pilot-openai-")[-1]
        run, attempt = ref.split("-")
        cases = self.branches[ref]
        if file.endswith("README.md"):
            return "\n".join(f"## Case {case['id']}" for case in cases)
        return json.dumps(
            {
                "suite": slug,
                "environment": "github-actions",
                "run_id": run,
                "run_attempt": attempt,
                "source_commit": f"sha{run}",
                "cases": cases,
            }
        )


def case(number="01", title="First scenario", result="passed"):
    return {
        "id": number,
        "title": title,
        "status": result,
        "checks": [{"passed": result == "passed"}],
    }


def test_uses_latest_success_with_a_published_passing_report():
    api = GitHubFixture(
        [
            candidate(106, conclusion="failure"),
            candidate(105),
            candidate(104),
            candidate(103, attempt=2),
            candidate(102),
        ],
        {
            "106-1": [case()],
            "104-1": [case(result="failed")],
            "103-2": [case()],
            "102-1": [case()],
        },
    )
    assert latest_publication(api, "batch-api") == ((103, 2), [case()])


def test_late_failure_does_not_downgrade_an_already_published_attempt():
    api = GitHubFixture(
        [candidate(103, attempt=2, conclusion="failure"), candidate(102)],
        {"103-1": [case()], "102-1": [case()]},
    )
    assert latest_publication(api, "batch-api", (103, 1)) == ((103, 1), [case()])


def test_missing_evidence_leaves_the_document_untouched():
    api = GitHubFixture([candidate(103)], {})
    with pytest.raises(ValueError, match="No successful published verification"):
        latest_publication(api, "batch-api")


def test_readme_update_keeps_older_quotes_and_targets_the_exact_attempt():
    original = f"<!-- {LATEST}:start -->\nOld links\n<!-- {LATEST}:end -->\n\n[Original quote](old)"
    content = readme_links("batch-api", (103, 2), [case()], korean=True)
    updated = replace_block(original, LATEST, content)
    assert updated.endswith("[Original quote](old)")
    assert "actions/runs/103/attempts/2" in updated
    assert current_in_block(updated, LATEST, "batch-api") == (103, 2)
    assert replace_block(updated, LATEST, content) == updated


def test_index_renders_new_scenarios_from_published_reports():
    counts = {
        "batch-api": ((103, 2), [case(), case("02", "Extra | scenario")]),
        "prompt-caching": ((101, 1), [case()]),
        "embeddings": ((101, 1), [case()]),
        "decisions-api": ((101, 1), [case()]),
        "llm": ((101, 1), [case()]),
    }
    rendered = index_links(counts)
    assert "Extra &#124; scenario" in rendered
    assert "verification/103-2#case-02" in rendered
    text = f"<!-- {INDEX}:start -->\n{rendered}\n<!-- {INDEX}:end -->\n"
    assert current_in_block(text, INDEX, "batch-api") == (103, 2)
