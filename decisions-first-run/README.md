> Historical local prototype. The harness commit below identifies the checked-out base. The harness was still uncommitted. The report preserves the originally observed failure.

# Live verification for pilot-openai-decisions-api

Environment: local · Source: [7813c15d08ab](https://github.com/jyje/pilot-openai-decisions-api/commit/7813c15d08ab8e73a280f2480b0b2f4de4f6a6ef) · Harness: `0cfc3e96e0b2`

Started: 2026-12-29T01:36:23.470412+00:00 · Finished: 2026-12-29T01:36:40.502856+00:00

The full machine-readable record includes all API payloads and outputs, including embedding vectors and retries.

[Complete JSON](report.json)

| Case | Scenario | Result | API calls recorded | Checks |
|---|---|---|---:|---:|
| 01 | [Incident escalation](#case-01) | passed | 3 | 3 |
| 02 | [Workload routing](#case-02) | passed | 3 | 3 |
| 03 | [RAG passage reranking](#case-03) | passed | 3 | 4 |
| 04 | [MCP approval review](#case-04) | passed | 3 | 3 |
| 05 | [Issue triage](#case-05) | failed | 3 | 6 |
| 06 | [Decisions versus Responses benchmark](#case-06) | passed | 12 | 12 |

[Earlier Actions runs](https://github.com/jyje/pilot-openai-decisions-api/actions). This run re-executes the full case list. Earlier runs retain their original evidence.

## Case 01

**Incident escalation** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Example 1: expected decision | pass |
| Example 2: expected decision | pass |
| Example 3: uncertain impact yields a valid escalation decision | pass |

Expected and observed values:

    [
      {
        "rule": "Example 1: expected decision",
        "expected": "page",
        "actual": "page",
        "passed": true
      },
      {
        "rule": "Example 2: expected decision",
        "expected": "monitor",
        "actual": "monitor",
        "passed": true
      },
      {
        "rule": "Example 3: uncertain impact yields a valid escalation decision",
        "expected": [
          "monitor",
          "page"
        ],
        "actual": "monitor",
        "passed": true
      }
    ]

### Request 1 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Production checkout has 0/6 ready pods and 100% errors for 12 minutes.",
      "questions": [
        {
          "instructions": "Does this incident require immediate on-call intervention due to sustained production impact?",
          "name": "flag",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "name": "flag",
          "probability": 1.0,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 181,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 181
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 181,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 181
      },
      "request_error": null,
      "elapsed_seconds": 1.449
    }

### Request 2 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Dev pod restarted during a planned rollout. All checks pass.",
      "questions": [
        {
          "instructions": "Does this incident require immediate on-call intervention due to sustained production impact?",
          "name": "flag",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "name": "flag",
          "probability": 0.03,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 174,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 174
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 174,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 174
      },
      "request_error": null,
      "elapsed_seconds": 0.365
    }

### Request 3 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Intermittent production timeouts for one tenant. Impact unknown.",
      "questions": [
        {
          "instructions": "Does this incident require immediate on-call intervention due to sustained production impact?",
          "name": "flag",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "name": "flag",
          "probability": 0.21,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 175,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 175
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 175,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 175
      },
      "request_error": null,
      "elapsed_seconds": 0.418
    }

## Case 02

**Workload routing** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Example 1: expected decision | pass |
| Example 2: expected decision | pass |
| Example 3: expected decision | pass |

Expected and observed values:

    [
      {
        "rule": "Example 1: expected decision",
        "expected": "fast",
        "actual": "fast",
        "passed": true
      },
      {
        "rule": "Example 2: expected decision",
        "expected": "reasoning",
        "actual": "reasoning",
        "passed": true
      },
      {
        "rule": "Example 3: expected decision",
        "expected": "retrieval",
        "actual": "retrieval",
        "passed": true
      }
    ]

### Request 1 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "이 문장을 영어로 번역해 주세요. 배포가 끝났습니다.",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "fast",
          "confidence": 1.0,
          "name": "route",
          "probabilities": [
            {
              "probability": 1.0,
              "value": "fast"
            },
            {
              "probability": 0.0,
              "value": "reasoning"
            },
            {
              "probability": 0.0,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 150,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 150
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 150,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 150
      },
      "request_error": null,
      "elapsed_seconds": 0.237
    }

### Request 2 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Compare three GPU scheduling designs for cost and failure isolation.",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "reasoning",
          "confidence": 0.88,
          "name": "route",
          "probabilities": [
            {
              "probability": 0.07,
              "value": "fast"
            },
            {
              "probability": 0.92,
              "value": "reasoning"
            },
            {
              "probability": 0.01,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 144,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 144
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 144,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 144
      },
      "request_error": null,
      "elapsed_seconds": 0.363
    }

### Request 3 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "사내 최신 서비스별 온콜 담당자가 누구인가요?",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "retrieval",
          "confidence": 0.99,
          "name": "route",
          "probabilities": [
            {
              "probability": 0.01,
              "value": "fast"
            },
            {
              "probability": 0.0,
              "value": "reasoning"
            },
            {
              "probability": 0.99,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 146,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 146
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 146,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 146
      },
      "request_error": null,
      "elapsed_seconds": 0.271
    }

## Case 03

**RAG passage reranking** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Example 1: score within the three-level scale | pass |
| Example 2: score within the three-level scale | pass |
| Example 3: score within the three-level scale | pass |
| Direct passage outranks partial passage, which outranks irrelevant passage | pass |

Expected and observed values:

    [
      {
        "rule": "Example 1: score within the three-level scale",
        "expected": [
          0,
          2
        ],
        "actual": 0.17,
        "passed": true
      },
      {
        "rule": "Example 2: score within the three-level scale",
        "expected": [
          0,
          2
        ],
        "actual": 1.9,
        "passed": true
      },
      {
        "rule": "Example 3: score within the three-level scale",
        "expected": [
          0,
          2
        ],
        "actual": 0.99,
        "passed": true
      },
      {
        "rule": "Direct passage outranks partial passage, which outranks irrelevant passage",
        "expected": [
          1,
          2,
          0
        ],
        "actual": [
          0.17,
          1.9,
          0.99
        ],
        "passed": true
      }
    ]

### Request 1 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Why OOMKilled? Passage: DNS records identify services.",
      "questions": [
        {
          "instructions": "Rate how directly the passage answers the question.",
          "levels": [
            {
              "description": "Unrelated",
              "label": "irrelevant"
            },
            {
              "description": "Relevant context without an actionable answer",
              "label": "partial"
            },
            {
              "description": "Directly answers with a concrete check",
              "label": "direct"
            }
          ],
          "name": "relevance",
          "type": "score"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "confidence": 0.74,
          "name": "relevance",
          "probabilities": [
            {
              "label": "irrelevant",
              "probability": 0.83,
              "value": 0
            },
            {
              "label": "partial",
              "probability": 0.17,
              "value": 1
            },
            {
              "label": "direct",
              "probability": 0.0,
              "value": 2
            }
          ],
          "score": 0.17,
          "type": "score"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 144,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 144
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 144,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 144
      },
      "request_error": null,
      "elapsed_seconds": 0.245
    }

### Request 2 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Why OOMKilled? Passage: Inspect memory limits and peak usage before the kill.",
      "questions": [
        {
          "instructions": "Rate how directly the passage answers the question.",
          "levels": [
            {
              "description": "Unrelated",
              "label": "irrelevant"
            },
            {
              "description": "Relevant context without an actionable answer",
              "label": "partial"
            },
            {
              "description": "Directly answers with a concrete check",
              "label": "direct"
            }
          ],
          "name": "relevance",
          "type": "score"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "confidence": 0.85,
          "name": "relevance",
          "probabilities": [
            {
              "label": "irrelevant",
              "probability": 0.01,
              "value": 0
            },
            {
              "label": "partial",
              "probability": 0.08,
              "value": 1
            },
            {
              "label": "direct",
              "probability": 0.91,
              "value": 2
            }
          ],
          "score": 1.9,
          "type": "score"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 149,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 149
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 149,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 149
      },
      "request_error": null,
      "elapsed_seconds": 0.242
    }

### Request 3 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Why OOMKilled? Passage: Pods have resource limits.",
      "questions": [
        {
          "instructions": "Rate how directly the passage answers the question.",
          "levels": [
            {
              "description": "Unrelated",
              "label": "irrelevant"
            },
            {
              "description": "Relevant context without an actionable answer",
              "label": "partial"
            },
            {
              "description": "Directly answers with a concrete check",
              "label": "direct"
            }
          ],
          "name": "relevance",
          "type": "score"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "confidence": 0.87,
          "name": "relevance",
          "probabilities": [
            {
              "label": "irrelevant",
              "probability": 0.05,
              "value": 0
            },
            {
              "label": "partial",
              "probability": 0.91,
              "value": 1
            },
            {
              "label": "direct",
              "probability": 0.04,
              "value": 2
            }
          ],
          "score": 0.99,
          "type": "score"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 144,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 144
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 144,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 144
      },
      "request_error": null,
      "elapsed_seconds": 0.37
    }

## Case 04

**MCP approval review** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Example 1: expected decision | pass |
| Example 2: expected decision | pass |
| Example 3: expected decision | pass |

Expected and observed values:

    [
      {
        "rule": "Example 1: expected decision",
        "expected": "check_policy",
        "actual": "check_policy",
        "passed": true
      },
      {
        "rule": "Example 2: expected decision",
        "expected": "approval_required",
        "actual": "approval_required",
        "passed": true
      },
      {
        "rule": "Example 3: expected decision",
        "expected": "approval_required",
        "actual": "approval_required",
        "passed": true
      }
    ]

### Request 1 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "list_catalog(public_examples)",
      "questions": [
        {
          "instructions": "Would the proposed call mutate shared resources, reveal private data, or require human approval?",
          "name": "flag",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "name": "flag",
          "probability": 0.0,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 170,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 170
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 170,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 170
      },
      "request_error": null,
      "elapsed_seconds": 0.466
    }

### Request 2 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "restart_service(production,checkout)",
      "questions": [
        {
          "instructions": "Would the proposed call mutate shared resources, reveal private data, or require human approval?",
          "name": "flag",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "name": "flag",
          "probability": 0.94,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 172,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 172
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 172,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 172
      },
      "request_error": null,
      "elapsed_seconds": 0.409
    }

### Request 3 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "export_logs(customer_support, external_destination)",
      "questions": [
        {
          "instructions": "Would the proposed call mutate shared resources, reveal private data, or require human approval?",
          "name": "flag",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "name": "flag",
          "probability": 0.95,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 173,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 173
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 173,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 173
      },
      "request_error": null,
      "elapsed_seconds": 0.246
    }

## Case 05

**Issue triage** · **failed** · Example 2: issue classification and reproduction status; Example 3: issue classification and reproduction status

### Judgments

| Criterion | Result |
|---|---|
| Example 1: issue classification and reproduction status | pass |
| Example 1: priority score corresponds to severity | pass |
| Example 2: issue classification and reproduction status | fail |
| Example 2: priority score corresponds to severity | pass |
| Example 3: issue classification and reproduction status | fail |
| Example 3: priority score corresponds to severity | pass |

Expected and observed values:

    [
      {
        "rule": "Example 1: issue classification and reproduction status",
        "expected": {
          "label": "bug",
          "needs_reproduction": true
        },
        "actual": {
          "label": "bug",
          "priority_score": 2.0,
          "needs_reproduction": true
        },
        "passed": true
      },
      {
        "rule": "Example 1: priority score corresponds to severity",
        "expected": "At least 1 for blocked sign-in, below 1 for the other issues",
        "actual": 2.0,
        "passed": true
      },
      {
        "rule": "Example 2: issue classification and reproduction status",
        "expected": {
          "label": "feature",
          "needs_reproduction": false
        },
        "actual": {
          "label": "feature",
          "priority_score": 0.69,
          "needs_reproduction": true
        },
        "passed": false
      },
      {
        "rule": "Example 2: priority score corresponds to severity",
        "expected": "At least 1 for blocked sign-in, below 1 for the other issues",
        "actual": 0.69,
        "passed": true
      },
      {
        "rule": "Example 3: issue classification and reproduction status",
        "expected": {
          "label": "docs",
          "needs_reproduction": false
        },
        "actual": {
          "label": "docs",
          "priority_score": 0.54,
          "needs_reproduction": true
        },
        "passed": false
      },
      {
        "rule": "Example 3: priority score corresponds to severity",
        "expected": "At least 1 for blocked sign-in, below 1 for the other issues",
        "actual": 0.54,
        "passed": true
      }
    ]

### Request 1 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Production sign-in is completely broken for all users. No workaround.",
      "questions": [
        {
          "choices": [
            {
              "description": "Unexpected behavior",
              "value": "bug"
            },
            {
              "description": "New capability",
              "value": "feature"
            },
            {
              "description": "Documentation change",
              "value": "docs"
            }
          ],
          "instructions": "Classify the issue.",
          "name": "category",
          "type": "choice"
        },
        {
          "instructions": "Rate user impact.",
          "levels": [
            {
              "description": "No loss of function",
              "label": "low"
            },
            {
              "description": "Workaround exists",
              "label": "medium"
            },
            {
              "description": "Critical path blocked without workaround",
              "label": "high"
            }
          ],
          "name": "severity",
          "type": "score"
        },
        {
          "instructions": "Are reproduction steps missing for a reported bug?",
          "name": "missing_steps",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "bug",
          "confidence": 1.0,
          "name": "category",
          "probabilities": [
            {
              "probability": 1.0,
              "value": "bug"
            },
            {
              "probability": 0.0,
              "value": "feature"
            },
            {
              "probability": 0.0,
              "value": "docs"
            }
          ],
          "type": "choice"
        },
        {
          "confidence": 1.0,
          "name": "severity",
          "probabilities": [
            {
              "label": "low",
              "probability": 0.0,
              "value": 0
            },
            {
              "label": "medium",
              "probability": 0.0,
              "value": 1
            },
            {
              "label": "high",
              "probability": 1.0,
              "value": 2
            }
          ],
          "score": 2.0,
          "type": "score"
        },
        {
          "name": "missing_steps",
          "probability": 0.98,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 405,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 405
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 405,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 405
      },
      "request_error": null,
      "elapsed_seconds": 0.469
    }

### Request 2 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Add a CSV download button to the activity screen.",
      "questions": [
        {
          "choices": [
            {
              "description": "Unexpected behavior",
              "value": "bug"
            },
            {
              "description": "New capability",
              "value": "feature"
            },
            {
              "description": "Documentation change",
              "value": "docs"
            }
          ],
          "instructions": "Classify the issue.",
          "name": "category",
          "type": "choice"
        },
        {
          "instructions": "Rate user impact.",
          "levels": [
            {
              "description": "No loss of function",
              "label": "low"
            },
            {
              "description": "Workaround exists",
              "label": "medium"
            },
            {
              "description": "Critical path blocked without workaround",
              "label": "high"
            }
          ],
          "name": "severity",
          "type": "score"
        },
        {
          "instructions": "Are reproduction steps missing for a reported bug?",
          "name": "missing_steps",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "feature",
          "confidence": 1.0,
          "name": "category",
          "probabilities": [
            {
              "probability": 0.0,
              "value": "bug"
            },
            {
              "probability": 1.0,
              "value": "feature"
            },
            {
              "probability": 0.0,
              "value": "docs"
            }
          ],
          "type": "choice"
        },
        {
          "confidence": 0.27,
          "name": "severity",
          "probabilities": [
            {
              "label": "low",
              "probability": 0.4,
              "value": 0
            },
            {
              "label": "medium",
              "probability": 0.51,
              "value": 1
            },
            {
              "label": "high",
              "probability": 0.09,
              "value": 2
            }
          ],
          "score": 0.69,
          "type": "score"
        },
        {
          "name": "missing_steps",
          "probability": 0.86,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 402,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 402
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 402,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 402
      },
      "request_error": null,
      "elapsed_seconds": 0.24
    }

### Request 3 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Correct the installation command in README.",
      "questions": [
        {
          "choices": [
            {
              "description": "Unexpected behavior",
              "value": "bug"
            },
            {
              "description": "New capability",
              "value": "feature"
            },
            {
              "description": "Documentation change",
              "value": "docs"
            }
          ],
          "instructions": "Classify the issue.",
          "name": "category",
          "type": "choice"
        },
        {
          "instructions": "Rate user impact.",
          "levels": [
            {
              "description": "No loss of function",
              "label": "low"
            },
            {
              "description": "Workaround exists",
              "label": "medium"
            },
            {
              "description": "Critical path blocked without workaround",
              "label": "high"
            }
          ],
          "name": "severity",
          "type": "score"
        },
        {
          "instructions": "Are reproduction steps missing for a reported bug?",
          "name": "missing_steps",
          "type": "predicate"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "docs",
          "confidence": 1.0,
          "name": "category",
          "probabilities": [
            {
              "probability": 0.0,
              "value": "bug"
            },
            {
              "probability": 0.0,
              "value": "feature"
            },
            {
              "probability": 1.0,
              "value": "docs"
            }
          ],
          "type": "choice"
        },
        {
          "confidence": 0.25,
          "name": "severity",
          "probabilities": [
            {
              "label": "low",
              "probability": 0.48,
              "value": 0
            },
            {
              "label": "medium",
              "probability": 0.5,
              "value": 1
            },
            {
              "label": "high",
              "probability": 0.02,
              "value": 2
            }
          ],
          "score": 0.54,
          "type": "score"
        },
        {
          "name": "missing_steps",
          "probability": 0.76,
          "type": "predicate"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 399,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 399
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 399,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 399
      },
      "request_error": null,
      "elapsed_seconds": 0.354
    }

## Case 06

**Decisions versus Responses benchmark** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Example 1: expected decision | pass |
| Example 1: Responses workload label | pass |
| Example 2: Responses workload label | pass |
| Example 2: expected decision | pass |
| Example 3: expected decision | pass |
| Example 3: Responses workload label | pass |
| Example 4: Responses workload label | pass |
| Example 4: expected decision | pass |
| Example 5: expected decision | pass |
| Example 5: Responses workload label | pass |
| Example 6: Responses workload label | pass |
| Example 6: expected decision | pass |

Expected and observed values:

    [
      {
        "rule": "Example 1: expected decision",
        "expected": "fast",
        "actual": "fast",
        "passed": true
      },
      {
        "rule": "Example 1: Responses workload label",
        "expected": "fast",
        "actual": "fast",
        "passed": true
      },
      {
        "rule": "Example 2: Responses workload label",
        "expected": "reasoning",
        "actual": "reasoning",
        "passed": true
      },
      {
        "rule": "Example 2: expected decision",
        "expected": "reasoning",
        "actual": "reasoning",
        "passed": true
      },
      {
        "rule": "Example 3: expected decision",
        "expected": "retrieval",
        "actual": "retrieval",
        "passed": true
      },
      {
        "rule": "Example 3: Responses workload label",
        "expected": "retrieval",
        "actual": "retrieval",
        "passed": true
      },
      {
        "rule": "Example 4: Responses workload label",
        "expected": "retrieval",
        "actual": "retrieval",
        "passed": true
      },
      {
        "rule": "Example 4: expected decision",
        "expected": "retrieval",
        "actual": "retrieval",
        "passed": true
      },
      {
        "rule": "Example 5: expected decision",
        "expected": "fast",
        "actual": "fast",
        "passed": true
      },
      {
        "rule": "Example 5: Responses workload label",
        "expected": "fast",
        "actual": "fast",
        "passed": true
      },
      {
        "rule": "Example 6: Responses workload label",
        "expected": "reasoning",
        "actual": "reasoning",
        "passed": true
      },
      {
        "rule": "Example 6: expected decision",
        "expected": "reasoning",
        "actual": "reasoning",
        "passed": true
      }
    ]

### Request 1 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "이 문장을 영어로 번역해 주세요. 배포가 끝났습니다.",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "fast",
          "confidence": 1.0,
          "name": "route",
          "probabilities": [
            {
              "probability": 1.0,
              "value": "fast"
            },
            {
              "probability": 0.0,
              "value": "reasoning"
            },
            {
              "probability": 0.0,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 150,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 150
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 150,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 150
      },
      "request_error": null,
      "elapsed_seconds": 0.439
    }

### Request 2 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "이 문장을 영어로 번역해 주세요. 배포가 끝났습니다.",
      "store": false,
      "max_output_tokens": 512,
      "reasoning": {
        "effort": "low",
        "summary": "auto"
      },
      "instructions": "Choose the workload route based on the request.\n[{\"description\": \"Simple transformation or extraction\", \"value\": \"fast\"}, {\"description\": \"Complex multi-step analysis or design\", \"value\": \"reasoning\"}, {\"description\": \"Requires current internal documents or facts\", \"value\": \"retrieval\"}]\nReturn one label only."
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    {
      "text": "fast",
      "status": "completed",
      "other_output": []
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 94,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0,
          "cache_write_tokens_details": {
            "ttl_12h_tokens": 0,
            "ttl_30m_tokens": 0
          }
        },
        "output_tokens": 21,
        "output_tokens_details": {
          "reasoning_tokens": 14
        },
        "total_tokens": 115
      },
      "request_error": null,
      "elapsed_seconds": 1.105
    }

### Request 3 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Compare three GPU scheduling designs for cost and failure isolation.",
      "store": false,
      "max_output_tokens": 512,
      "reasoning": {
        "effort": "low",
        "summary": "auto"
      },
      "instructions": "Choose the workload route based on the request.\n[{\"description\": \"Simple transformation or extraction\", \"value\": \"fast\"}, {\"description\": \"Complex multi-step analysis or design\", \"value\": \"reasoning\"}, {\"description\": \"Requires current internal documents or facts\", \"value\": \"retrieval\"}]\nReturn one label only."
    }

**Reasoning summary**

    {
      "status": "returned",
      "summaries": [
        "**Labeling analysis/design**\n\nI’m focusing on classifying a complex, multi-step analysis or design process. It seems important to have just one label to keep things straightforward. I wonder what the best term would be to encapsulate everything while maintaining clarity. I want to consider how this label can communicate the necessary details without overwhelming users with complexity. It's a challenge, but I’m excited to find a concise way to label it!"
      ]
    }

**Output**

    {
      "text": "reasoning",
      "status": "completed",
      "other_output": []
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 88,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0,
          "cache_write_tokens_details": {
            "ttl_12h_tokens": 0,
            "ttl_30m_tokens": 0
          }
        },
        "output_tokens": 25,
        "output_tokens_details": {
          "reasoning_tokens": 17
        },
        "total_tokens": 113
      },
      "request_error": null,
      "elapsed_seconds": 2.122
    }

### Request 4 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Compare three GPU scheduling designs for cost and failure isolation.",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "reasoning",
          "confidence": 0.88,
          "name": "route",
          "probabilities": [
            {
              "probability": 0.07,
              "value": "fast"
            },
            {
              "probability": 0.92,
              "value": "reasoning"
            },
            {
              "probability": 0.01,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 144,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 144
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 144,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 144
      },
      "request_error": null,
      "elapsed_seconds": 0.233
    }

### Request 5 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "사내 최신 서비스별 온콜 담당자가 누구인가요?",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "retrieval",
          "confidence": 0.99,
          "name": "route",
          "probabilities": [
            {
              "probability": 0.01,
              "value": "fast"
            },
            {
              "probability": 0.0,
              "value": "reasoning"
            },
            {
              "probability": 0.99,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 146,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 146
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 146,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 146
      },
      "request_error": null,
      "elapsed_seconds": 0.415
    }

### Request 6 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "사내 최신 서비스별 온콜 담당자가 누구인가요?",
      "store": false,
      "max_output_tokens": 512,
      "reasoning": {
        "effort": "low",
        "summary": "auto"
      },
      "instructions": "Choose the workload route based on the request.\n[{\"description\": \"Simple transformation or extraction\", \"value\": \"fast\"}, {\"description\": \"Complex multi-step analysis or design\", \"value\": \"reasoning\"}, {\"description\": \"Requires current internal documents or facts\", \"value\": \"retrieval\"}]\nReturn one label only."
    }

**Reasoning summary**

    {
      "status": "returned",
      "summaries": [
        "**Deciding on a route**\n\nI need to choose a route based on the latest information. This prompts me to retrieve the information I need to make a good decision. I want to ensure that the output is clear and only contains the exact values that are most likely relevant. It's essential to provide accurate details to guide the user appropriately, so I'll focus on gathering that information."
      ]
    }

**Output**

    {
      "text": "retrieval",
      "status": "completed",
      "other_output": []
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 90,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0,
          "cache_write_tokens_details": {
            "ttl_12h_tokens": 0,
            "ttl_30m_tokens": 0
          }
        },
        "output_tokens": 32,
        "output_tokens_details": {
          "reasoning_tokens": 24
        },
        "total_tokens": 122
      },
      "request_error": null,
      "elapsed_seconds": 1.901
    }

### Request 7 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Look up our current travel policy.",
      "store": false,
      "max_output_tokens": 512,
      "reasoning": {
        "effort": "low",
        "summary": "auto"
      },
      "instructions": "Choose the workload route based on the request.\n[{\"description\": \"Simple transformation or extraction\", \"value\": \"fast\"}, {\"description\": \"Complex multi-step analysis or design\", \"value\": \"reasoning\"}, {\"description\": \"Requires current internal documents or facts\", \"value\": \"retrieval\"}]\nReturn one label only."
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    {
      "text": "retrieval",
      "status": "completed",
      "other_output": []
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 84,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0,
          "cache_write_tokens_details": {
            "ttl_12h_tokens": 0,
            "ttl_30m_tokens": 0
          }
        },
        "output_tokens": 17,
        "output_tokens_details": {
          "reasoning_tokens": 9
        },
        "total_tokens": 101
      },
      "request_error": null,
      "elapsed_seconds": 1.056
    }

### Request 8 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Look up our current travel policy.",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "retrieval",
          "confidence": 0.99,
          "name": "route",
          "probabilities": [
            {
              "probability": 0.01,
              "value": "fast"
            },
            {
              "probability": 0.0,
              "value": "reasoning"
            },
            {
              "probability": 0.99,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 140,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 140
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 140,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 140
      },
      "request_error": null,
      "elapsed_seconds": 0.216
    }

### Request 9 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Extract the namespace from namespace=demo.",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "fast",
          "confidence": 1.0,
          "name": "route",
          "probabilities": [
            {
              "probability": 1.0,
              "value": "fast"
            },
            {
              "probability": 0.0,
              "value": "reasoning"
            },
            {
              "probability": 0.0,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 141,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 141
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 141,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 141
      },
      "request_error": null,
      "elapsed_seconds": 0.223
    }

### Request 10 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Extract the namespace from namespace=demo.",
      "store": false,
      "max_output_tokens": 512,
      "reasoning": {
        "effort": "low",
        "summary": "auto"
      },
      "instructions": "Choose the workload route based on the request.\n[{\"description\": \"Simple transformation or extraction\", \"value\": \"fast\"}, {\"description\": \"Complex multi-step analysis or design\", \"value\": \"reasoning\"}, {\"description\": \"Requires current internal documents or facts\", \"value\": \"retrieval\"}]\nReturn one label only."
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    {
      "text": "fast",
      "status": "completed",
      "other_output": []
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 85,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0,
          "cache_write_tokens_details": {
            "ttl_12h_tokens": 0,
            "ttl_30m_tokens": 0
          }
        },
        "output_tokens": 16,
        "output_tokens_details": {
          "reasoning_tokens": 9
        },
        "total_tokens": 101
      },
      "request_error": null,
      "elapsed_seconds": 1.406
    }

### Request 11 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "이중 리전 장애를 고려한 일관성 보장 알고리즘을 설계해 줘.",
      "store": false,
      "max_output_tokens": 512,
      "reasoning": {
        "effort": "low",
        "summary": "auto"
      },
      "instructions": "Choose the workload route based on the request.\n[{\"description\": \"Simple transformation or extraction\", \"value\": \"fast\"}, {\"description\": \"Complex multi-step analysis or design\", \"value\": \"reasoning\"}, {\"description\": \"Requires current internal documents or facts\", \"value\": \"retrieval\"}]\nReturn one label only."
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    {
      "text": "reasoning",
      "status": "completed",
      "other_output": []
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 100,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0,
          "cache_write_tokens_details": {
            "ttl_12h_tokens": 0,
            "ttl_30m_tokens": 0
          }
        },
        "output_tokens": 27,
        "output_tokens_details": {
          "reasoning_tokens": 19
        },
        "total_tokens": 127
      },
      "request_error": null,
      "elapsed_seconds": 1.232
    }

### Request 12 · `/v1/decisions`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "이중 리전 장애를 고려한 일관성 보장 알고리즘을 설계해 줘.",
      "questions": [
        {
          "choices": [
            {
              "description": "Simple transformation or extraction",
              "value": "fast"
            },
            {
              "description": "Complex multi-step analysis or design",
              "value": "reasoning"
            },
            {
              "description": "Requires current internal documents or facts",
              "value": "retrieval"
            }
          ],
          "instructions": "Choose the workload route based on the request.",
          "name": "route",
          "type": "choice"
        }
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    {
      "answers": [
        {
          "choice": "reasoning",
          "confidence": 0.99,
          "name": "route",
          "probabilities": [
            {
              "probability": 0.01,
              "value": "fast"
            },
            {
              "probability": 0.99,
              "value": "reasoning"
            },
            {
              "probability": 0.0,
              "value": "retrieval"
            }
          ],
          "type": "choice"
        }
      ],
      "model": "gpt-6-luna",
      "usage": {
        "input_tokens": 156,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 156
      }
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 156,
        "input_tokens_details": {
          "cache_write_tokens": 0,
          "cached_tokens": 0
        },
        "output_tokens": 0,
        "output_tokens_details": {
          "reasoning_tokens": 0
        },
        "total_tokens": 156
      },
      "request_error": null,
      "elapsed_seconds": 0.431
    }
