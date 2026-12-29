# Live verification for pilot-openai-embeddings

Environment: local · Source: [be64c2040b9e](https://github.com/jyje/pilot-openai-embeddings/commit/be64c2040b9ef6d38ad4d38fce384f926c2749d7) · Harness: `d5c942168741`

Started: 2026-12-29T01:39:53.294292+00:00 · Finished: 2026-12-29T01:39:54.711061+00:00

The full machine-readable record includes all API payloads and outputs, including embedding vectors and retries.

[Complete JSON](report.json)

| Case | Scenario | Result | API calls recorded | Checks |
|---|---|---|---:|---:|
| 01 | [Cross-language runbook search](#case-01) | passed | 1 | 4 |
| 02 | [Duplicate issue search](#case-02) | passed | 1 | 4 |
| 03 | [Platform request routing](#case-03) | passed | 1 | 4 |
| 04 | [MCP tool discovery](#case-04) | passed | 1 | 4 |

[Earlier Actions runs](https://github.com/jyje/pilot-openai-embeddings/actions). This run re-executes the full case list. Earlier runs retain their original evidence.

## Case 01

**Cross-language runbook search** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Embedding indices match the request | pass |
| Query 1: expected candidate ranks first | pass |
| Query 2: expected candidate ranks first | pass |
| Query 3: expected candidate ranks first | pass |

Expected and observed values:

    [
      {
        "rule": "Embedding indices match the request",
        "expected": [
          0,
          1,
          2,
          3,
          4,
          5
        ],
        "actual": [
          0,
          1,
          2,
          3,
          4,
          5
        ],
        "passed": true
      },
      {
        "rule": "Query 1: expected candidate ranks first",
        "expected": "Inspect OOMKilled memory limits",
        "actual": [
          {
            "candidate": "Inspect OOMKilled memory limits",
            "cosine_similarity": 0.32263878522850126
          },
          {
            "candidate": "Inspect pending pod node capacity",
            "cosine_similarity": 0.21565117913346565
          },
          {
            "candidate": "Check image registry credentials",
            "cosine_similarity": 0.1236581534514792
          }
        ],
        "passed": true
      },
      {
        "rule": "Query 2: expected candidate ranks first",
        "expected": "Check image registry credentials",
        "actual": [
          {
            "candidate": "Check image registry credentials",
            "cosine_similarity": 0.315161590762666
          },
          {
            "candidate": "Inspect OOMKilled memory limits",
            "cosine_similarity": 0.18229318793460028
          },
          {
            "candidate": "Inspect pending pod node capacity",
            "cosine_similarity": 0.1576444204548837
          }
        ],
        "passed": true
      },
      {
        "rule": "Query 3: expected candidate ranks first",
        "expected": "Inspect pending pod node capacity",
        "actual": [
          {
            "candidate": "Inspect pending pod node capacity",
            "cosine_similarity": 0.15148413614865366
          },
          {
            "candidate": "Inspect OOMKilled memory limits",
            "cosine_similarity": 0.1025157025907599
          },
          {
            "candidate": "Check image registry credentials",
            "cosine_similarity": 0.09214857649494955
          }
        ],
        "passed": true
      }
    ]

### Request 1 · `/v1/embeddings`

**Input**

    {
      "model": "text-embedding-3-small",
      "input": [
        "Check image registry credentials",
        "Inspect OOMKilled memory limits",
        "Inspect pending pod node capacity",
        "메모리 부족으로 종료",
        "이미지 다운로드 권한 오류",
        "스케줄링할 노드가 없어요"
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    [
      {
        "index": 0,
        "dimensions": 1536
      },
      {
        "index": 1,
        "dimensions": 1536
      },
      {
        "index": 2,
        "dimensions": 1536
      },
      {
        "index": 3,
        "dimensions": 1536
      },
      {
        "index": 4,
        "dimensions": 1536
      },
      {
        "index": 5,
        "dimensions": 1536
      }
    ]

**Usage and API outcome**

    {
      "usage": {
        "prompt_tokens": 57,
        "total_tokens": 57
      },
      "request_error": null,
      "elapsed_seconds": 0.566
    }

## Case 02

**Duplicate issue search** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Embedding indices match the request | pass |
| Query 1: expected candidate ranks first | pass |
| Query 2: expected candidate ranks first | pass |
| Query 3: expected candidate ranks first | pass |

Expected and observed values:

    [
      {
        "rule": "Embedding indices match the request",
        "expected": [
          0,
          1,
          2,
          3,
          4,
          5
        ],
        "actual": [
          0,
          1,
          2,
          3,
          4,
          5
        ],
        "passed": true
      },
      {
        "rule": "Query 1: expected candidate ranks first",
        "expected": "PDF export missing Korean characters",
        "actual": [
          {
            "candidate": "PDF export missing Korean characters",
            "cosine_similarity": 0.5259642292210329
          },
          {
            "candidate": "Upload times out for large files",
            "cosine_similarity": 0.16585474526244542
          },
          {
            "candidate": "Login loops after SSO",
            "cosine_similarity": 0.10724990597011062
          }
        ],
        "passed": true
      },
      {
        "rule": "Query 2: expected candidate ranks first",
        "expected": "Upload times out for large files",
        "actual": [
          {
            "candidate": "Upload times out for large files",
            "cosine_similarity": 0.43559147226045064
          },
          {
            "candidate": "PDF export missing Korean characters",
            "cosine_similarity": 0.21192654623290355
          },
          {
            "candidate": "Login loops after SSO",
            "cosine_similarity": 0.18404700937369392
          }
        ],
        "passed": true
      },
      {
        "rule": "Query 3: expected candidate ranks first",
        "expected": "Login loops after SSO",
        "actual": [
          {
            "candidate": "Login loops after SSO",
            "cosine_similarity": 0.6574025816644093
          },
          {
            "candidate": "PDF export missing Korean characters",
            "cosine_similarity": 0.2075696063212195
          },
          {
            "candidate": "Upload times out for large files",
            "cosine_similarity": 0.1877387190420562
          }
        ],
        "passed": true
      }
    ]

### Request 1 · `/v1/embeddings`

**Input**

    {
      "model": "text-embedding-3-small",
      "input": [
        "Upload times out for large files",
        "Login loops after SSO",
        "PDF export missing Korean characters",
        "한글 PDF 글자가 사라져요",
        "대용량 업로드 시간 초과",
        "SSO 후 로그인 화면 반복"
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    [
      {
        "index": 0,
        "dimensions": 1536
      },
      {
        "index": 1,
        "dimensions": 1536
      },
      {
        "index": 2,
        "dimensions": 1536
      },
      {
        "index": 3,
        "dimensions": 1536
      },
      {
        "index": 4,
        "dimensions": 1536
      },
      {
        "index": 5,
        "dimensions": 1536
      }
    ]

**Usage and API outcome**

    {
      "usage": {
        "prompt_tokens": 50,
        "total_tokens": 50
      },
      "request_error": null,
      "elapsed_seconds": 0.297
    }

## Case 03

**Platform request routing** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Embedding indices match the request | pass |
| Query 1: expected candidate ranks first | pass |
| Query 2: expected candidate ranks first | pass |
| Query 3: expected candidate ranks first | pass |

Expected and observed values:

    [
      {
        "rule": "Embedding indices match the request",
        "expected": [
          0,
          1,
          2,
          3,
          4,
          5
        ],
        "actual": [
          0,
          1,
          2,
          3,
          4,
          5
        ],
        "passed": true
      },
      {
        "rule": "Query 1: expected candidate ranks first",
        "expected": "Delivery: rollbacks and deployment history",
        "actual": [
          {
            "candidate": "Delivery: rollbacks and deployment history",
            "cosine_similarity": 0.27945227818338314
          },
          {
            "candidate": "Data: vector index and document ingestion",
            "cosine_similarity": 0.11342863308445314
          },
          {
            "candidate": "Compute: GPU allocation and quota",
            "cosine_similarity": 0.11006328034694231
          }
        ],
        "passed": true
      },
      {
        "rule": "Query 2: expected candidate ranks first",
        "expected": "Compute: GPU allocation and quota",
        "actual": [
          {
            "candidate": "Compute: GPU allocation and quota",
            "cosine_similarity": 0.39074929611429626
          },
          {
            "candidate": "Delivery: rollbacks and deployment history",
            "cosine_similarity": 0.10919519507486417
          },
          {
            "candidate": "Data: vector index and document ingestion",
            "cosine_similarity": 0.08829621286109374
          }
        ],
        "passed": true
      },
      {
        "rule": "Query 3: expected candidate ranks first",
        "expected": "Data: vector index and document ingestion",
        "actual": [
          {
            "candidate": "Data: vector index and document ingestion",
            "cosine_similarity": 0.2696879032422505
          },
          {
            "candidate": "Delivery: rollbacks and deployment history",
            "cosine_similarity": 0.1188529816541793
          },
          {
            "candidate": "Compute: GPU allocation and quota",
            "cosine_similarity": 0.005318819057058063
          }
        ],
        "passed": true
      }
    ]

### Request 1 · `/v1/embeddings`

**Input**

    {
      "model": "text-embedding-3-small",
      "input": [
        "Compute: GPU allocation and quota",
        "Data: vector index and document ingestion",
        "Delivery: rollbacks and deployment history",
        "배포를 이전 버전으로 되돌려주세요",
        "GPU 한도를 늘려주세요",
        "검색 인덱스에 문서를 넣고 싶어요"
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    [
      {
        "index": 0,
        "dimensions": 1536
      },
      {
        "index": 1,
        "dimensions": 1536
      },
      {
        "index": 2,
        "dimensions": 1536
      },
      {
        "index": 3,
        "dimensions": 1536
      },
      {
        "index": 4,
        "dimensions": 1536
      },
      {
        "index": 5,
        "dimensions": 1536
      }
    ]

**Usage and API outcome**

    {
      "usage": {
        "prompt_tokens": 65,
        "total_tokens": 65
      },
      "request_error": null,
      "elapsed_seconds": 0.254
    }

## Case 04

**MCP tool discovery** · **passed** · All recorded checks passed.

### Judgments

| Criterion | Result |
|---|---|
| Embedding indices match the request | pass |
| Query 1: expected candidate ranks first | pass |
| Query 2: expected candidate ranks first | pass |
| Query 3: expected candidate ranks first | pass |

Expected and observed values:

    [
      {
        "rule": "Embedding indices match the request",
        "expected": [
          0,
          1,
          2,
          3,
          4,
          5
        ],
        "actual": [
          0,
          1,
          2,
          3,
          4,
          5
        ],
        "passed": true
      },
      {
        "rule": "Query 1: expected candidate ranks first",
        "expected": "get_logs: read container log messages",
        "actual": [
          {
            "candidate": "get_logs: read container log messages",
            "cosine_similarity": 0.3019031573868875
          },
          {
            "candidate": "query_metrics: fetch Prometheus time series",
            "cosine_similarity": 0.22686702628991354
          },
          {
            "candidate": "list_pods: list workloads in a namespace",
            "cosine_similarity": 0.14070534812189314
          }
        ],
        "passed": true
      },
      {
        "rule": "Query 2: expected candidate ranks first",
        "expected": "query_metrics: fetch Prometheus time series",
        "actual": [
          {
            "candidate": "query_metrics: fetch Prometheus time series",
            "cosine_similarity": 0.2621757371279551
          },
          {
            "candidate": "list_pods: list workloads in a namespace",
            "cosine_similarity": 0.2122144265480993
          },
          {
            "candidate": "get_logs: read container log messages",
            "cosine_similarity": 0.14845325397154724
          }
        ],
        "passed": true
      },
      {
        "rule": "Query 3: expected candidate ranks first",
        "expected": "list_pods: list workloads in a namespace",
        "actual": [
          {
            "candidate": "list_pods: list workloads in a namespace",
            "cosine_similarity": 0.3937597777184855
          },
          {
            "candidate": "get_logs: read container log messages",
            "cosine_similarity": 0.1465486926925513
          },
          {
            "candidate": "query_metrics: fetch Prometheus time series",
            "cosine_similarity": 0.08616585086900737
          }
        ],
        "passed": true
      }
    ]

### Request 1 · `/v1/embeddings`

**Input**

    {
      "model": "text-embedding-3-small",
      "input": [
        "list_pods: list workloads in a namespace",
        "query_metrics: fetch Prometheus time series",
        "get_logs: read container log messages",
        "최근 컨테이너 로그",
        "시간대별 CPU 사용량",
        "이 네임스페이스에 실행 중인 파드"
      ]
    }

**Reasoning summary**

    {
      "status": "not exposed by this endpoint",
      "summaries": []
    }

**Output**

    [
      {
        "index": 0,
        "dimensions": 1536
      },
      {
        "index": 1,
        "dimensions": 1536
      },
      {
        "index": 2,
        "dimensions": 1536
      },
      {
        "index": 3,
        "dimensions": 1536
      },
      {
        "index": 4,
        "dimensions": 1536
      },
      {
        "index": 5,
        "dimensions": 1536
      }
    ]

**Usage and API outcome**

    {
      "usage": {
        "prompt_tokens": 60,
        "total_tokens": 60
      },
      "request_error": null,
      "elapsed_seconds": 0.247
    }
