"""Submit one Responses Batch with all 12 requests and retain its complete lifecycle."""

import json
import os
import re
import time
from pathlib import Path

from evidence import response_text

TERMINAL = {"completed", "failed", "expired", "cancelled"}
PATTERNS = {
    1: [
        (r"\bimage\b", r"tag|name|registry|credential|pull secret"),
        (r"memory|OOM", r"limit|usage|request|pressure"),
        (r"node|schedul|resources?", r"capacit|available|resources?|events?|fit"),
    ],
    3: [
        (r"CSV", r"내보내|내보냈|다운로드|추출"),
        (r"웹소켓|websocket", r"재연결", r"복원|복구|재설정|연결"),
        (r"모델", r"60초|1분", r"캐시"),
    ],
}
TICKET_PATTERNS = [r"503", r"delay|lag|slow", r"2\s*minute|expir|timeout"]
OOM_TERMINATION_CHECK = (r"\bkubectl\s+describe\s+pod\b", r"\breason:\s*OOMKilled\b")


def term_criteria(case, index):
    patterns = PATTERNS[case][index]
    if (case, index) == (1, 1):
        return (patterns, OOM_TERMINATION_CHECK)
    return (patterns,)


def matches_terms(criteria, text):
    return any(
        all(re.search(pattern, text, re.IGNORECASE) for pattern in group)
        for group in criteria
    )


def prepare(client, module, metadata):
    requests = [request for case in range(1, 5) for request in module.preview(case)]
    for request in requests:
        request["body"].update(
            reasoning={"effort": "medium", "summary": "auto"}, store=False
        )
    metadata.update(requests=requests, timeline=[], entries={})
    if path := os.getenv("PILOT_BATCH_SUBMISSION"):
        saved = json.loads((Path(path).parent / "submission.json").read_text())
        sent = [
            json.loads(line)
            for line in (Path(path).parent / "requests.jsonl").read_text().splitlines()
        ]
        if requests != sent:
            raise ValueError("Saved Batch input differs from current fixture")
        batch_id = saved["id"]
        metadata["timeline"].append(saved)
    elif batch_id := os.getenv("PILOT_BATCH_ID"):
        job = client.batches.retrieve(batch_id)
        if (
            job.endpoint != "/v1/responses"
            or (job.metadata or {}).get("pilot") != "public_verification"
        ):
            raise ValueError("Batch does not belong to the public verification suite")
        saved_input = client.files.content(job.input_file_id).text
        if requests != [json.loads(line) for line in saved_input.splitlines()]:
            raise ValueError("Batch inputs differ from the current public fixtures")
        metadata["resumed_batch_id"] = batch_id
        metadata["timeline"].append(job.model_dump(mode="json"))
    else:
        payload = "".join(
            json.dumps(row, ensure_ascii=False) + "\n" for row in requests
        )
        uploaded = client.files.create(
            file=("requests.jsonl", payload.encode()), purpose="batch"
        )
        metadata["upload"] = uploaded.model_dump(mode="json")
        batch = client.batches.create(
            input_file_id=uploaded.id,
            endpoint="/v1/responses",
            completion_window="24h",
            metadata={"pilot": "public_verification"},
        )
        batch_id = batch.id
        metadata["timeline"].append(batch.model_dump(mode="json"))

    deadline = time.monotonic() + int(os.getenv("PILOT_BATCH_TIMEOUT", "1200"))
    while True:
        latest = client.batches.retrieve(batch_id).model_dump(mode="json")
        if latest != metadata["timeline"][-1]:
            metadata["timeline"].append(latest)
        if latest["status"] in TERMINAL or time.monotonic() >= deadline:
            break
        time.sleep(10)

    for file_id in (latest["output_file_id"], latest["error_file_id"]):
        if file_id:
            for line in client.files.content(file_id).text.splitlines():
                entry = json.loads(line)
                metadata["entries"][entry["custom_id"]] = entry
    return metadata


def assess(case, module, evidence, data):
    latest = data["timeline"][-1]
    evidence.check("Batch reaches completed status", "completed", latest["status"])
    _, _, expected = module.sample(case)
    for index, label in enumerate(expected):
        request = data["requests"][(case - 1) * 3 + index]
        entry = data["entries"].get(request["custom_id"], {})
        envelope = entry.get("response") or {}
        body = envelope.get("body") or {}
        evidence.record(
            "/v1/responses",
            request["body"],
            output=body or None,
            error=entry.get("error") or body.get("error"),
        )
        text = response_text(body)
        evidence.check(
            f"{index + 1}. Successful response",
            [200, "completed"],
            [envelope.get("status_code"), body.get("status")],
        )
        if case in PATTERNS:
            criteria = term_criteria(case, index)
            matches = matches_terms(criteria, text)
            if case == 3:
                matches = matches and len(text.strip().splitlines()) == 1
            evidence.check(
                f"{index + 1}. Required terms"
                + (" in a single line" if case == 3 else ""),
                {"example": label, "accepted_pattern_groups": criteria},
                text,
                matches,
            )
        elif case == 2:
            evidence.check(
                f"{index + 1}. Responsible team", label, text.strip().lower()
            )
        else:
            try:
                ticket = json.loads(text)
            except json.JSONDecodeError:
                ticket = {}
            service = json.loads(label)["service"]
            matches = (
                isinstance(ticket, dict)
                and set(ticket) == {"service", "symptom"}
                and isinstance(ticket["service"], str)
                and ticket["service"].strip().casefold() == service
                and isinstance(ticket["symptom"], str)
                and re.search(TICKET_PATTERNS[index], ticket["symptom"], re.IGNORECASE)
            )
            evidence.check(
                f"{index + 1}. Ticket schema and extracted values (service identifier is case-insensitive)",
                {
                    "keys": ["service", "symptom"],
                    "service": service,
                    "symptom_pattern": TICKET_PATTERNS[index],
                },
                text,
                matches,
            )
