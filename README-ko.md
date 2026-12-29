# Pilot OpenAI LLM

[English](README.md) · [한국어](README-ko.md)

[예제 노트북](notebooks/main.ipynb)은 공식 OpenAI Python SDK를 사용해 채팅 응답을 스트리밍합니다. 1부터 10까지 출력하는 Python 함수를 작성해 달라는 한국어 프롬프트를 사용합니다.

## 노트북 실행

저장소 루트에서 가상환경을 만들고 노트북 의존성을 설치합니다.

```sh
uv venv
uv pip install -r requirements-seed.txt jupyterlab
```

이미 `notebooks/.env` 심볼릭 링크가 있으면 그대로 사용합니다. 링크가 없으면 `notebooks/sample.env`를 `notebooks/.env`로 복사하고 로컬 복사본에 `OPENAI_API_KEY`를 설정합니다. 노트북은 기본적으로 OpenAI API에서 `gpt-6-luna`를 사용합니다. 다른 모델을 쓰려면 `OPENAI_MODEL`을 설정합니다. 로컬 OpenAI 호환 서버를 쓰려면 `OPENAI_BASE_URL`도 설정합니다.

JupyterLab을 시작한 후 `main.ipynb`를 엽니다.

```sh
.venv/bin/jupyter lab notebooks
```

## 실제 추론 검증

저장소 루트에서 `.venv/bin/python verify_inference.py`를 실행합니다. 스크립트는 정해진 일정 문제를 Responses API에 보내고, 정답과 API가 제공한 reasoning 요약을 확인합니다. `INFERENCE_REPORT`에 파일 경로를 지정하면 JSON 결과를 저장합니다.

[OpenAI live inference 워크플로](https://github.com/jyje/pilot-openai-llm/actions/workflows/inference.yml)는 Actions의 `OPENAI_API_KEY` Secret을 사용합니다. 실행 요약에서 입력, reasoning 요약, 출력, 기대값, 토큰 사용량을 확인할 수 있습니다. JSON 결과는 `inference-report` 아티팩트에서 받을 수 있습니다.

## 전체 실제 API 검증

[GitHub Actions](https://github.com/jyje/pilot-openai-llm/actions/workflows/live-verification.yml)에서 2개 사례를 실제 OpenAI API로 실행합니다. 실행 요약의 영구 보고서에서 전체 입력, 실제 응답, reasoning 요약 제공 여부, 판정 기준을 확인할 수 있습니다.

이전 실행은 [일정 추론 1건](https://github.com/jyje/pilot-openai-llm/actions/runs/52424287288)을 다뤘습니다. 전체 워크플로에서는 모든 사례를 같은 기록 형식으로 다시 실행합니다. [검증 방법](https://github.com/jyje/pilot-openai-llm/tree/main/verification)
