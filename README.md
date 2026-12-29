# Local live verification evidence
The final local run used the listed source commits and all 20 pytest cases.
| Pilot | Result | Source | Evidence |
|---|---:|---|---|
| Batch API | 4/4 passed | [74e0bc2](https://github.com/jyje/pilot-openai-batch-api/commit/74e0bc2b41d26872721191ca5a70c1e48077997a) | [Report](batch-api/README.md) · [JSON](batch-api/report.json) |
| Decisions API | 6/6 passed | [8f86944](https://github.com/jyje/pilot-openai-decisions-api/commit/8f86944f6d61c8a7cab10c2ab5819ef4ba650915) | [Report](decisions-api/README.md) · [JSON](decisions-api/report.json) |
| Embeddings | 4/4 passed | [be64c20](https://github.com/jyje/pilot-openai-embeddings/commit/be64c2040b9ef6d38ad4d38fce384f926c2749d7) | [Report](embeddings/README.md) · [JSON](embeddings/report.json) |
| LLM | 2/2 passed | [d5c9421](https://github.com/jyje/pilot-openai-llm/commit/d5c9421687417218a57153b14db1e196fdcc64bc) | [Report](llm/README.md) · [JSON](llm/report.json) |
| Prompt Caching | 4/4 passed | [e3a74c5](https://github.com/jyje/pilot-openai-prompt-caching/commit/e3a74c5893f95d2e9c2efe1a199359375c4feae7) | [Report](prompt-caching/README.md) · [JSON](prompt-caching/report.json) |

## Initial Decisions issue-triage failure

The first local run found that feature and documentation requests could incorrectly be marked as needing reproduction. The source now applies reproduction checks only to bugs. [Original failed run](decisions-first-run/README.md) · [Original JSON](decisions-first-run/report.json)

## Follow-up runs

- Batch API, 4/4: [Report](batch-api-followup/README.md) · [JSON](batch-api-followup/report.json)
- Prompt Caching, 4/4: [Report](prompt-caching-followup/README.md) · [JSON](prompt-caching-followup/report.json)
- Batch input-matched collection, 4/4: [Report](batch-api-resumed/README.md) · [JSON](batch-api-resumed/report.json)
