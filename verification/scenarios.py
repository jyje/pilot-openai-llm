"""Live scenarios backed by each pilot's checked-in sample data."""

import ast
import json
import re
from collections import defaultdict
from uuid import uuid4

from evidence import response_text, summaries

CASES = {
    "batch-api": [
        "Kubernetes incident checks",
        "CI failure routing",
        "Korean release notes",
        "Support ticket extraction",
    ],
    "prompt-caching": [
        "Service ownership lookup",
        "Routing table prompt ordering",
        "Log retention prompt length",
        "GPU quota update",
    ],
    "embeddings": [
        "Cross-language runbook search",
        "Duplicate issue search",
        "Platform request routing",
        "MCP tool discovery",
    ],
    "decisions-api": [
        "Incident escalation",
        "Workload routing",
        "RAG passage reranking",
        "MCP approval review",
        "Issue triage",
        "Decisions versus Responses benchmark",
    ],
    "llm": ["Python function streaming", "Scheduling inference with reasoning summary"],
}

LUNA = "gpt-6-luna"


def responses(client, evidence, payload, require_summary=False):
    for _ in range(3 if require_summary else 1):
        body = evidence.call("/v1/responses", client.responses.create, payload)
        if body["status"] != "completed" or not response_text(body) or summaries(body):
            break
    return body


def cache(case, client, module, evidence):
    measured = defaultdict(list)
    cache_key = f"pilot-verification-{uuid4().hex}"
    for index, (group, prompt, expected) in enumerate(module.prompts(case), start=1):
        payload = module.request_payload(case, group, prompt, cache_key)
        body = responses(client, evidence, payload)
        actual = response_text(body).strip()
        evidence.check(f"{index}. {group} lookup matches", expected, actual)
        usage = body.get("usage") or {}
        details = usage.get("input_tokens_details") or {}
        measured[group].append(
            {
                "input": usage.get("input_tokens"),
                "cache_read": details.get("cached_tokens"),
                "cache_write": details.get("cache_write_tokens"),
            }
        )
    evidence.check(
        "Every call reports input and cache-read tokens",
        True,
        dict(measured),
        all(
            row["input"] is not None and row["cache_read"] is not None
            for rows in measured.values()
            for row in rows
        ),
    )
    reads = {
        group: [row["cache_read"] or 0 for row in rows]
        for group, rows in measured.items()
    }
    eligible_groups = {
        1: ("fixed",),
        2: ("last",),
        3: ("long",),
        4: ("before", "after"),
    }
    for group in eligible_groups[case]:
        evidence.check(
            f"{group}: repeated requests reuse an eligible prefix",
            "At least one repeated request has nonzero cache reads",
            reads[group],
            any(reads[group][1:]),
        )
    if case == 2:
        evidence.check(
            "Question-first requests change the cacheable prefix",
            [0, 0, 0],
            reads["first"],
        )
    if case == 3:
        evidence.check(
            "Short prompts are below the cacheable length", [0, 0, 0], reads["short"]
        )
    if case == 4:
        after_write = measured["after"][0]["cache_write"] or 0
        evidence.check(
            "Edited catalog reuses its unchanged prefix and writes its changed suffix",
            "Positive cache reads and writes on the first edited request",
            measured["after"][0],
            reads["after"][0] > 0 and after_write > 0,
        )


def embeddings(case, client, module, evidence):
    docs, queries, expected = module.sample(case)
    body = evidence.call(
        "/v1/embeddings",
        client.embeddings.create,
        {"model": module.MODEL, "input": docs + queries},
    )
    data = sorted(body["data"], key=lambda item: item["index"])
    evidence.check(
        "Embedding indices match the request",
        list(range(len(docs + queries))),
        [item["index"] for item in data],
    )
    vectors = [item["embedding"] for item in data]
    if len(vectors) != len(docs + queries):
        return
    split = len(docs)
    for number, (vector, target) in enumerate(
        zip(vectors[split:], expected, strict=True), 1
    ):
        scores = [module.cosine(vector, candidate) for candidate in vectors[:split]]
        ranking = sorted(range(split), key=scores.__getitem__, reverse=True)
        evidence.check(
            f"Query {number}: expected candidate ranks first",
            docs[target],
            [{"candidate": docs[i], "cosine_similarity": scores[i]} for i in ranking],
            ranking[0] == target,
        )


def decision_label(case, index, expected, actual, evidence):
    label = f"Example {index + 1}"
    if case == 1 and index == 2:
        evidence.check(
            f"{label}: uncertain impact yields a valid escalation decision",
            ["monitor", "page"],
            actual,
            actual in ("monitor", "page"),
        )
    elif case == 3:
        evidence.check(
            f"{label}: score within the three-level scale",
            [0, 2],
            actual,
            isinstance(actual, (float, int)) and 0 <= actual <= 2,
        )
    elif case == 5:
        evidence.check(
            f"{label}: issue classification and reproduction status",
            {
                "label": expected["label"],
                "needs_reproduction": expected["needs_reproduction"],
            },
            actual,
            isinstance(actual, dict)
            and actual["label"] == expected["label"]
            and actual["needs_reproduction"] == expected["needs_reproduction"],
        )
        value = actual.get("priority_score") if isinstance(actual, dict) else None
        evidence.check(
            f"{label}: priority score corresponds to severity",
            "At least 1 for blocked sign-in, below 1 for the other issues",
            value,
            isinstance(value, (int, float))
            and ((value >= 1) if index == 0 else value < 1),
        )
    else:
        evidence.check(f"{label}: expected decision", expected, actual)


def decisions(case, client, module, evidence):
    sample = module.sample(case)
    scores = []
    for index, (prompt, expected_answers) in enumerate(sample.EXAMPLES):
        requests = ["decisions", "responses"] if case == 6 else ["decisions"]
        if index % 2:
            requests.reverse()
        for endpoint in requests:
            if endpoint == "decisions":
                payload = {
                    "model": module.MODEL,
                    "input": prompt,
                    "questions": sample.QUESTIONS,
                }
                body = evidence.call("/v1/decisions", client.decisions.create, payload)
                actual = module.interpret(case, body["answers"], 0.7)
                expected = module.interpret(case, expected_answers, 0.7)
                decision_label(case, index, expected, actual, evidence)
                if case == 3:
                    scores.append(actual)
            else:
                question = sample.QUESTIONS[0]
                payload = {
                    "model": module.MODEL,
                    "input": prompt,
                    "store": False,
                    "max_output_tokens": 512,
                    "reasoning": {"effort": "low", "summary": "auto"},
                    "instructions": question["instructions"]
                    + "\n"
                    + json.dumps(question["choices"])
                    + "\nReturn one label only.",
                }
                body = responses(client, evidence, payload)
                evidence.check(
                    f"Example {index + 1}: Responses workload label",
                    sample.LABELS[index],
                    response_text(body).strip(),
                )
    if case == 3:
        evidence.check(
            "Direct passage outranks partial passage, which outranks irrelevant passage",
            [1, 2, 0],
            scores,
            all(isinstance(x, (float, int)) for x in scores)
            and scores[1] > scores[2] > scores[0],
        )


def streaming(client, notebook, evidence):
    code_cell = notebook["cells"][2]
    assignment = ast.parse("".join(code_cell["source"])).body[0]
    question = ast.literal_eval(assignment.value)
    chat_payload = {
        "model": LUNA,
        "messages": [{"role": "user", "content": question}],
        "stream": True,
        "stream_options": {"include_usage": True},
    }
    chat_chunks = []
    chat_text = []
    with client.chat.completions.create(**chat_payload) as stream:
        for chunk in stream:
            chat_chunks.append(chunk.model_dump(mode="json"))
            if chunk.choices and chunk.choices[0].delta.content:
                chat_text.append(chunk.choices[0].delta.content)
    chat_output = "".join(chat_text)
    evidence.record(
        "/v1/chat/completions",
        chat_payload,
        output={
            "text": chat_output,
            "chunks": chat_chunks,
            "usage": next(
                (chunk["usage"] for chunk in chat_chunks if chunk["usage"]), None
            ),
        },
    )
    evidence.check(
        "Notebook Chat Completions stream returned text", True, bool(chat_output)
    )
    payload = {
        "model": LUNA,
        "input": question,
        "instructions": "Return a Python function using a loop and range to print 1 through 10.",
        "reasoning": {"effort": "low", "summary": "auto"},
        "max_output_tokens": 512,
        "store": False,
    }
    chunks = []
    with client.responses.stream(**payload) as stream:
        for event in stream:
            if event.type == "response.output_text.delta":
                chunks.append(event.delta)
        body = stream.get_final_response().model_dump(mode="json")
    evidence.record("/v1/responses", {**payload, "stream": True}, output=body)
    text = response_text(body)
    evidence.check(
        "Streamed deltas reconstruct the final text",
        text,
        {"text": "".join(chunks), "delta_count": len(chunks)},
        bool(chunks) and "".join(chunks) == text,
    )
    code = re.search(r"```(?:python)?\s*(.*?)```", text, re.DOTALL)
    try:
        tree = ast.parse(code[1] if code else text)
    except SyntaxError:
        tree = ast.Module(body=[])
    has_function = any(isinstance(node, ast.FunctionDef) for node in ast.walk(tree))
    calls = {
        node.func.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    }
    has_bounds = any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "range"
        and len(node.args) == 2
        and all(isinstance(arg, ast.Constant) for arg in node.args)
        and [arg.value for arg in node.args] == [1, 11]
        for node in ast.walk(tree)
    )
    evidence.check(
        "Python has a function, print, and range(1, 11)",
        {"function": True, "print": True, "bounds": True},
        {"function": has_function, "print": "print" in calls, "bounds": has_bounds},
    )


def scheduling(client, module, evidence):
    payload = {
        "model": module.MODEL,
        "input": module.PROMPT,
        "store": False,
        "reasoning": {"effort": "medium", "summary": "auto"},
        "text": {"format": {"type": "json_object"}},
        "max_output_tokens": 1024,
    }
    body = responses(client, evidence, payload, require_summary=True)
    try:
        answer = json.loads(response_text(body))
    except ValueError:
        answer = None
    evidence.check("Correct schedule and minimum duration", module.EXPECTED, answer)
    evidence.check("API returned a reasoning summary", True, bool(summaries(body)))
