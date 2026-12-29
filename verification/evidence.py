"""Record requests and verifiable checks without capturing authentication headers."""

import time

from openai import APIError


def response_text(body):
    return "".join(
        part["text"]
        for item in body.get("output", [])
        for part in item.get("content", [])
        if part["type"] == "output_text"
    )


def summaries(body):
    return [
        part["text"]
        for item in body.get("output", [])
        if item["type"] == "reasoning"
        for part in item.get("summary", [])
        if part["text"].strip()
    ]


class Evidence:
    def __init__(self, item):
        self.item = item

    def check(self, rule, expected, actual, passed=None):
        self.item["checks"].append(
            {
                "rule": rule,
                "expected": expected,
                "actual": actual,
                "passed": expected == actual if passed is None else bool(passed),
            }
        )

    def record(self, endpoint, payload, *, output=None, error=None, elapsed=None):
        if endpoint == "/v1/responses":
            reasoning = {
                "status": "returned"
                if output and summaries(output)
                else "not returned",
                "summaries": summaries(output) if output else [],
            }
        else:
            reasoning = {"status": "not exposed by this endpoint", "summaries": []}
        self.item["requests"].append(
            {
                "endpoint": endpoint,
                "input": payload,
                "output": output,
                "reasoning": reasoning,
                "error": error,
                "elapsed_seconds": elapsed,
            }
        )

    def call(self, endpoint, method, payload):
        start = time.monotonic()
        try:
            result = method(**payload).model_dump(mode="json")
        except APIError as exc:
            self.record(
                endpoint,
                payload,
                error={
                    "type": type(exc).__name__,
                    "http_status": getattr(exc, "status_code", None),
                    "code": getattr(exc, "code", None),
                },
                elapsed=round(time.monotonic() - start, 3),
            )
            raise
        self.record(
            endpoint, payload, output=result, elapsed=round(time.monotonic() - start, 3)
        )
        return result
