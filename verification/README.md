# OpenAI pilot verification

These pytest suites exercise the actual OpenAI API against the synthetic data checked into five pilot repositories. Every run identifies the source and harness commits, reports all planned cases, and records the API payloads, provider responses, and expected versus actual judgments. Only the published JSON includes bulk output such as embedding vectors. The run summary includes the full textual inputs, textual outputs, reasoning summaries when supplied, and evidence calculations.

| Pilot | Live cases | Previous evidence |
|---|---:|---|
| [Batch API](https://github.com/jyje/pilot-openai-batch-api/actions) | 4 | [Case 01 preview](https://github.com/jyje/pilot-openai-batch-api/actions/runs/52410123397) |
| [Prompt Caching](https://github.com/jyje/pilot-openai-prompt-caching/actions) | 4 | [Case 01 preview](https://github.com/jyje/pilot-openai-prompt-caching/actions/runs/52410137500) |
| [Embeddings](https://github.com/jyje/pilot-openai-embeddings/actions) | 4 | [Case 01 preview](https://github.com/jyje/pilot-openai-embeddings/actions/runs/52410090139) |
| [Decisions API](https://github.com/jyje/pilot-openai-decisions-api/actions) | 6 | [Case 06 preview](https://github.com/jyje/pilot-openai-decisions-api/actions/runs/52421436141) |
| [LLM](https://github.com/jyje/pilot-openai-llm/actions) | 2 | [Scheduling inference only](https://github.com/jyje/pilot-openai-llm/actions/runs/52424287288) |

The full run supersedes those coverage gaps by rerunning each repository's complete case list. Existing Actions records describe their original runs.

## Evidence and judgments

- **Batch API** submits all 12 requests, records the job transitions, collects result and error files, and checks each returned answer against scenario-specific rules.
- **Prompt Caching** checks all lookup answers and requires real cache reads for reusable prefixes. It also checks the question-first and short-prompt controls, and requires an edited catalog to reuse the unchanged prefix and write the changed suffix. [OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching)
- **Embeddings** checks the returned index order and expected top-ranked candidate using cosine similarity for every query. The JSON contains the returned vectors as well as their input documents.
- **Decisions API** checks typed labels, scores, approval and issue-triage rules. The paired benchmark uses the same cases in both endpoints and records status, latency, usage and expected label for each.
- **LLM** checks that the notebook's Chat Completions stream emits text, checks Responses stream reconstruction and Python structure, and validates the separate scheduling answer and reasoning summary.

Provider responses that omit reasoning summaries are marked as such per request. For Decisions, Embeddings and the notebook's Chat Completions stream, the report states that the endpoint does not expose that summary. It preserves the typed decisions, vectors or streamed output as appropriate. The scheduling check retries a missing reasoning summary up to twice and preserves each attempt.

## Run locally

In a Python 3.12 environment install the dependencies, and point the harness at a local pilot checkout.

```sh
uv venv
uv pip install -r requirements-seed.txt 'pytest>=8,<10'
PILOT_REPO="$HOME/repo/jyje/pilot-openai-decisions-api" \
  PILOT_EVIDENCE=/tmp/decisions-live-evidence \
  .venv/bin/python -m pytest -q -p no:cacheprovider verification/test_live.py
```

The harness can use the pilot's ignored `.env` when `OPENAI_API_KEY` is absent from the shell environment. GitHub Actions uses the repository secret. The harness sends credentials only to the official OpenAI API endpoint and does not include request headers in reports.
