# Live verification for pilot-openai-llm

Environment: local · Source: [d5c942168741](https://github.com/jyje/pilot-openai-llm/commit/d5c9421687417218a57153b14db1e196fdcc64bc) · Harness: `d5c942168741`

Started: 2026-12-29T01:39:53.245248+00:00 · Finished: 2026-12-29T01:40:00.717571+00:00

The full machine-readable record includes all API payloads and outputs, including embedding vectors and retries.

[Complete JSON](report.json)

| Case | Scenario | Result | API calls recorded | Checks |
|---|---|---|---:|---:|
| 01 | [Python function streaming](#case-01) | passed | 2 | 3 |
| 02 | [Scheduling inference with reasoning summary](#case-02) | passed | 2 | 2 |

[Earlier Actions runs](https://github.com/jyje/pilot-openai-llm/actions). This run re-executes the full case list. Earlier runs retain their original evidence.

## Case 01

**Python function streaming** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Notebook Chat Completions stream returned text | pass |
| Streamed deltas reconstruct the final text | pass |
| Python has a function, print, and range(1, 11) | pass |

Expected and observed values:

    [
      {
        "rule": "Notebook Chat Completions stream returned text",
        "expected": true,
        "actual": true,
        "passed": true
      },
      {
        "rule": "Streamed deltas reconstruct the final text",
        "expected": "```python\ndef print_numbers():\n    for i in range(1, 11):\n        print(i)\n```",
        "actual": {
          "text": "```python\ndef print_numbers():\n    for i in range(1, 11):\n        print(i)\n```",
          "delta_count": 23
        },
        "passed": true
      },
      {
        "rule": "Python has a function, print, and range(1, 11)",
        "expected": {
          "function": true,
          "print": true,
          "bounds": true
        },
        "actual": {
          "function": true,
          "print": true,
          "bounds": true
        },
        "passed": true
      }
    ]

### Request 1 · `/v1/chat/completions`

**Input**

    {
      "model": "gpt-6-luna",
      "messages": [
        {
          "role": "user",
          "content": "Python으로 1부터 10까지 출력하는 함수 만들어주세요"
        }
      ],
      "stream": true,
      "stream_options": {
        "include_usage": true
      }
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    ```python
    def print_numbers():
        for number in range(1, 11):
            print(number)

    print_numbers()
    ```

**Usage and API outcome**

    {
      "usage": {
        "completion_tokens": 29,
        "prompt_tokens": 19,
        "total_tokens": 48,
        "completion_tokens_details": {
          "accepted_prediction_tokens": 0,
          "audio_tokens": 0,
          "reasoning_tokens": 0,
          "rejected_prediction_tokens": 0,
          "text_tokens": null
        },
        "prompt_tokens_details": {
          "audio_tokens": 0,
          "cache_write_tokens": 0,
          "cached_tokens": 0,
          "image_tokens": null,
          "text_tokens": null
        }
      },
      "request_error": null,
      "elapsed_seconds": null
    }

### Request 2 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Python으로 1부터 10까지 출력하는 함수 만들어주세요",
      "instructions": "Return a Python function using a loop and range to print 1 through 10.",
      "reasoning": {
        "effort": "low",
        "summary": "auto"
      },
      "max_output_tokens": 512,
      "store": false,
      "stream": true
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    {
      "text": "```python\ndef print_numbers():\n    for i in range(1, 11):\n        print(i)\n```",
      "status": "completed",
      "other_output": []
    }

**Usage and API outcome**

    {
      "usage": {
        "input_tokens": 40,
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
          "reasoning_tokens": 0
        },
        "total_tokens": 67
      },
      "request_error": null,
      "elapsed_seconds": null
    }

## Case 02

**Scheduling inference with reasoning summary** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Correct schedule and minimum duration | pass |
| API returned a reasoning summary | pass |

Expected and observed values:

    [
      {
        "rule": "Correct schedule and minimum duration",
        "expected": {
          "order": [
            "C",
            "A",
            "B"
          ],
          "finish_minute": 10
        },
        "actual": {
          "order": [
            "C",
            "A",
            "B"
          ],
          "finish_minute": 10
        },
        "passed": true
      },
      {
        "rule": "API returned a reasoning summary",
        "expected": true,
        "actual": true,
        "passed": true
      }
    ]

### Request 1 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Three jobs share one runner. A takes 3 minutes, B takes 5, and C takes 2. B must run after A, and C must finish by minute 4. Jobs cannot overlap, and the runner starts at minute 0. Find the only valid order and minimum finish time. Return a JSON object with order (an array of job names) and finish_minute (an integer).",
      "store": false,
      "reasoning": {
        "effort": "medium",
        "summary": "auto"
      },
      "text": {
        "format": {
          "type": "json_object"
        }
      },
      "max_output_tokens": 1024
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    {
      "text": "{\"order\":[\"C\",\"A\",\"B\"],\"finish_minute\":10}",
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
        "output_tokens": 174,
        "output_tokens_details": {
          "reasoning_tokens": 149
        },
        "total_tokens": 262
      },
      "request_error": null,
      "elapsed_seconds": 1.819
    }

### Request 2 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Three jobs share one runner. A takes 3 minutes, B takes 5, and C takes 2. B must run after A, and C must finish by minute 4. Jobs cannot overlap, and the runner starts at minute 0. Find the only valid order and minimum finish time. Return a JSON object with order (an array of job names) and finish_minute (an integer).",
      "store": false,
      "reasoning": {
        "effort": "medium",
        "summary": "auto"
      },
      "text": {
        "format": {
          "type": "json_object"
        }
      },
      "max_output_tokens": 1024
    }

**Reasoning summary**

    {
      "status": "returned",
      "summaries": [
        "**Analyzing task precedence**\n\nI need to reason through the task structure with certain constraints. For example, A must come before B (so B follows A), and C can finish within a limit of 4 but can start at 0. This lets me figure out possible orders, like ABC, ACB, CAB. However, only CAB is valid because it respects the completion time constraints. JSON format will be the output; I should keep this structured and clear."
      ]
    }

**Output**

    {
      "text": "{\"order\":[\"C\",\"A\",\"B\"],\"finish_minute\":10}",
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
        "output_tokens": 158,
        "output_tokens_details": {
          "reasoning_tokens": 133
        },
        "total_tokens": 246
      },
      "request_error": null,
      "elapsed_seconds": 2.464
    }
