# OpenAI pilot verification

These pytest suites exercise the actual OpenAI API against the synthetic data checked into five pilot repositories. Every run identifies the source and harness commits, reports all planned cases, and records the API payloads, provider responses, and expected versus actual judgments. Only the published JSON includes bulk output such as embedding vectors. The run summary includes the full textual inputs, textual outputs, reasoning summaries when supplied, and evidence calculations.

| Pilot | Previous evidence |
|---|---|
| [Batch API](https://github.com/jyje/pilot-openai-batch-api/actions) | [Case 01 preview](https://github.com/jyje/pilot-openai-batch-api/actions/runs/52410123397) |
| [Prompt Caching](https://github.com/jyje/pilot-openai-prompt-caching/actions) | [Case 01 preview](https://github.com/jyje/pilot-openai-prompt-caching/actions/runs/52410137500) |
| [Embeddings](https://github.com/jyje/pilot-openai-embeddings/actions) | [Case 01 preview](https://github.com/jyje/pilot-openai-embeddings/actions/runs/52410090139) |
| [Decisions API](https://github.com/jyje/pilot-openai-decisions-api/actions) | [Case 06 preview](https://github.com/jyje/pilot-openai-decisions-api/actions/runs/52421436141) |
| [LLM](https://github.com/jyje/pilot-openai-llm/actions) | [Scheduling inference only](https://github.com/jyje/pilot-openai-llm/actions/runs/52424287288) |

The full run supersedes those coverage gaps by rerunning each repository's complete case list. Existing Actions records describe their original runs.

## Published verification index

The index lists the cases from the latest successful published CI report for each repository. Each case link opens the judgment and the full textual request and response evidence. The accompanying JSON includes the unabridged API payloads, raw vectors, and all recorded attempts.

[Local evidence for the original 20-scenario baseline](https://github.com/jyje/pilot-openai-llm/tree/verification/local-d5c9421)

<!-- verification:index:start -->
| Pilot | Action runs | Public reports |
|---|---|---|
| Batch API | [CI run](https://github.com/jyje/pilot-openai-batch-api/actions/runs/52725049396) | [Local baseline](https://github.com/jyje/pilot-openai-llm/tree/verification/local-d5c9421/batch-api-resumed) · [CI](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52725049396-1) |
| Prompt Caching | [CI run](https://github.com/jyje/pilot-openai-prompt-caching/actions/runs/52427673281) | [Local](https://github.com/jyje/pilot-openai-llm/tree/verification/local-d5c9421/prompt-caching-followup) · [CI](https://github.com/jyje/pilot-openai-prompt-caching/tree/verification/52427673281-1) |
| Embeddings | [CI run](https://github.com/jyje/pilot-openai-embeddings/actions/runs/52426963335) | [Local](https://github.com/jyje/pilot-openai-llm/tree/verification/local-d5c9421/embeddings) · [CI](https://github.com/jyje/pilot-openai-embeddings/tree/verification/52426963335-1) |
| Decisions API | [CI run](https://github.com/jyje/pilot-openai-decisions-api/actions/runs/52426964300) | [Local](https://github.com/jyje/pilot-openai-llm/tree/verification/local-d5c9421/decisions-api) · [CI](https://github.com/jyje/pilot-openai-decisions-api/tree/verification/52426964300-1) |
| LLM | [CI run](https://github.com/jyje/pilot-openai-llm/actions/runs/52426940584) | [Local](https://github.com/jyje/pilot-openai-llm/tree/verification/local-d5c9421/llm) · [CI](https://github.com/jyje/pilot-openai-llm/tree/verification/52426940584-1) |

### Scenario results

| Pilot | Case | Scenario | Local | CI | Evidence |
|---|---:|---|---|---|---|
| Batch API | 01 | Kubernetes incident checks | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52725049396-1#case-01) |
| Batch API | 02 | CI failure routing | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52725049396-1#case-02) |
| Batch API | 03 | Korean release notes | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52725049396-1#case-03) |
| Batch API | 04 | Support ticket extraction | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52725049396-1#case-04) |
| Prompt Caching | 01 | Service ownership lookup | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-prompt-caching/tree/verification/52427673281-1#case-01) |
| Prompt Caching | 02 | Routing table prompt ordering | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-prompt-caching/tree/verification/52427673281-1#case-02) |
| Prompt Caching | 03 | Log retention prompt length | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-prompt-caching/tree/verification/52427673281-1#case-03) |
| Prompt Caching | 04 | GPU quota update | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-prompt-caching/tree/verification/52427673281-1#case-04) |
| Embeddings | 01 | Cross-language runbook search | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-embeddings/tree/verification/52426963335-1#case-01) |
| Embeddings | 02 | Duplicate issue search | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-embeddings/tree/verification/52426963335-1#case-02) |
| Embeddings | 03 | Platform request routing | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-embeddings/tree/verification/52426963335-1#case-03) |
| Embeddings | 04 | MCP tool discovery | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-embeddings/tree/verification/52426963335-1#case-04) |
| Decisions API | 01 | Incident escalation | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-decisions-api/tree/verification/52426964300-1#case-01) |
| Decisions API | 02 | Workload routing | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-decisions-api/tree/verification/52426964300-1#case-02) |
| Decisions API | 03 | RAG passage reranking | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-decisions-api/tree/verification/52426964300-1#case-03) |
| Decisions API | 04 | MCP approval review | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-decisions-api/tree/verification/52426964300-1#case-04) |
| Decisions API | 05 | Issue triage | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-decisions-api/tree/verification/52426964300-1#case-05) |
| Decisions API | 06 | Decisions versus Responses benchmark | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-decisions-api/tree/verification/52426964300-1#case-06) |
| LLM | 01 | Python function streaming | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-llm/tree/verification/52426940584-1#case-01) |
| LLM | 02 | Scheduling inference with reasoning summary | Passed | Passed | [Input, output and judgment](https://github.com/jyje/pilot-openai-llm/tree/verification/52426940584-1#case-02) |
<!-- verification:index:end -->

### Preserved earlier results

- [First local Decisions result](https://github.com/jyje/pilot-openai-llm/tree/verification/local-d5c9421/decisions-first-run) records the issue-triage failure. The corrected rule requests reproduction only for bug reports.
- [First full Batch CI](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52426962147-1) retains the capitalization mismatch reported by the original ticket criterion and the original OpenAI Batch lifecycle. The [earlier successful input-matched collection](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52428555884-1) re-evaluates those same 12 API responses with the corrected criterion.
- [Separate fresh Batch retry](https://github.com/jyje/pilot-openai-batch-api/actions/runs/52427635560) reached the CI collection cutoff. [Recovery CI](https://github.com/jyje/pilot-openai-batch-api/actions/runs/52725049396) collected the same 12 responses after OpenAI completed the Batch and passed all four scenarios. [Public recovery evidence](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52725049396-1)
- [First full Prompt Caching CI](https://github.com/jyje/pilot-openai-prompt-caching/tree/verification/52426963591-1) retains the zero cache reads observed before adding explicit breakpoints. The follow-up confirms cache reuse and changed-suffix writes.

## Representative results

These quotes come from live responses or recorded judgments. The pilot READMEs show representative inputs and outputs for every scenario, with the selected failures and limitations explained alongside them.

| Pilot | Observed success | Observed failure or control |
|---|---|---|
| Batch API | `pytest assertion failed` → `quality` | The original case-sensitive ticket check rejected `{"service":"Search","symptom":"Indexing is delayed"}`. |
| Prompt Caching | The edited quota returned `32 GPUs`, with 1,128 cached tokens read and 1,124 written. | Putting the changing question first produced cache reads of `[0, 0, 0]` while returning the correct region. |
| Embeddings | `메모리 부족으로 종료` ranked `Inspect OOMKilled memory limits` first at 0.32264. | The registry credentials candidate ranked last at 0.12366. |
| Decisions API | `Compare three GPU scheduling designs for cost and failure isolation.` → `reasoning` | The first local CSV feature example incorrectly set `needs_reproduction` to `true`. |
| LLM | `{"order":["C","A","B"],"finish_minute":10}` matched the scheduling answer. | An earlier CI run recorded two attempts without a reasoning summary before receiving one on attempt three. |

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

## How the links stay current

The **Sync verification links** workflow runs after a successful **Full live verification** on `main`. It confirms the matching numbered attempt has a public report and that every case passed before updating the marked block in each README. The LLM repository also reconciles the shared index every 15 minutes on GitHub Actions. Manually run **Sync verification links** to refresh it sooner. GitHub can delay scheduled runs.

The workflows use their own repository tokens to write documentation. The shared index reads the other repositories’ public reports. The published report branches are retained per attempt. References outside the managed blocks are permanent citations to the evidence they describe.

## Add a scenario

1. Add a synthetic fixture and notebook to the pilot, with the expected result documented in English and Korean.
2. Register the case in the verification harness and add its live assertions. Include the actual API request, response, and judgment in its evidence.
3. Pin the pilot’s **Full live verification** workflow and its harness checkout to the commit with the new case. When the full run passes and publishes its report, the index takes its labels and counts from that report.
