"""Render the same complete evidence in a run summary and a public report."""

import json

from evidence import response_text


def code(value):
    source = (
        value
        if isinstance(value, str)
        else json.dumps(value, ensure_ascii=False, indent=2)
    )
    return (
        "\n".join("    " + line if line.strip() else "" for line in source.splitlines())
        or "    (empty)"
    )


def one_line(value):
    return str(value).replace("|", "&#124;").replace("\n", " ")


def markdown(report):
    suite = report["suite"]
    repo = f"pilot-openai-{suite}"
    repo_url = f"https://github.com/jyje/{repo}"
    source = report["source_commit"]
    lines = [
        f"# Live verification for {repo}",
        (
            f"Environment: {report['environment']} · Source: [{source[:12]}]({repo_url}/commit/{source}) "
            f"· Harness: `{report['harness_commit'][:12]}`"
        ),
        f"Started: {report['started_at']} · Finished: {report['finished_at']}",
        (
            "The full machine-readable record includes all API payloads and outputs, "
            "including embedding vectors and retries."
        ),
    ]
    if report["run_id"]:
        run = report["run_id"]
        branch = f"verification/{run}-{report['run_attempt']}"
        lines.append(
            f"[Actions run]({repo_url}/actions/runs/{run}) · "
            f"[Permanent report]({repo_url}/tree/{branch}) · "
            f"[Complete JSON]({repo_url}/blob/{branch}/report.json)"
        )
    else:
        lines.append("[Complete JSON](report.json)")
    lines += [
        "| Case | Scenario | Result | API calls recorded | Checks |",
        "|---|---|---|---:|---:|",
    ]
    for item in report["cases"]:
        lines.append(
            f"| {item['id']} | [{item['title']}](#case-{item['id']}) | {item['status']} | "
            f"{len(item['requests'])} | {len(item['checks'])} |"
        )
    lines.append(
        f"[Earlier Actions runs]({repo_url}/actions). This run re-executes the full case list. "
        "Earlier runs retain their original evidence."
    )
    if batch := report.get("batch"):
        if resumed := batch.get("resumed_batch_id"):
            lines.append(
                f"Reevaluated Batch `{resumed}` after matching its input file to the checked-in cases."
            )
        lines.extend(
            [
                "## Batch lifecycle",
                code(
                    [
                        {
                            "id": step["id"],
                            "status": step["status"],
                            "request_counts": step.get("request_counts"),
                        }
                        for step in batch.get("timeline", [])
                    ]
                ),
            ]
        )
        if batch.get("error"):
            lines.append(code(batch["error"]))
    for item in report["cases"]:
        lines += [
            f"## Case {item['id']}",
            f"**{item['title']}** · **{item['status']}** · {one_line(item['reason'])}",
        ]
        if item["checks"]:
            lines.extend(["### Judgments", "| Criterion | Result |", "|---|---|"])
            lines.extend(
                f"| {one_line(check['rule'])} | {'pass' if check['passed'] else 'fail'} |"
                for check in item["checks"]
            )
            lines.extend(["Expected and observed values:", code(item["checks"])])
        if not item["requests"] and "fixture_input" in item:
            lines.extend(["### Fixture input", code(item["fixture_input"])])
        for index, request in enumerate(item["requests"], 1):
            endpoint = request["endpoint"]
            output = request["output"]
            if output and endpoint == "/v1/responses":
                text = response_text(output)
                displayed = {
                    "text": text,
                    "status": output.get("status"),
                    "other_output": [
                        part
                        for part in output.get("output", [])
                        if part["type"] not in {"message", "reasoning"}
                    ],
                }
            elif output and endpoint == "/v1/embeddings":
                displayed = [
                    {"index": row["index"], "dimensions": len(row["embedding"])}
                    for row in output["data"]
                ]
            elif output and endpoint == "/v1/chat/completions":
                displayed = output["text"]
            else:
                displayed = output
            lines.extend(
                [
                    f"### Request {index} · `{endpoint}`",
                    "**Input**",
                    code(request["input"]),
                    "**Reasoning summary**",
                    code(request["reasoning"]),
                    "**Output**",
                    code(displayed),
                    "**Usage and API outcome**",
                    code(
                        {
                            "usage": output.get("usage") if output else None,
                            "request_error": request["error"],
                            "elapsed_seconds": request["elapsed_seconds"],
                        }
                    ),
                ]
            )
    return (
        "\n\n".join(
            "\n".join(group) if isinstance(group, list) else group
            for group in _tables(lines)
        )
        + "\n"
    )


def _tables(lines):
    table = []
    for line in lines:
        if line.startswith("|"):
            table.append(line)
        else:
            if table:
                yield table
                table = []
            yield line
    if table:
        yield table
