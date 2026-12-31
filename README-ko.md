<div align="center">

# Pilot OpenAI LLM

Python 코드 스트리밍과 일정 추론의 구조화 응답, API의 reasoning 요약을 검증합니다.

[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB)](https://www.python.org/)
[![OpenAI model](https://img.shields.io/badge/OpenAI-gpt--6--luna-10A37F)](https://developers.openai.com/api/docs/models/gpt-6-luna)
[![Jupyter](https://img.shields.io/badge/Notebooks-Jupyter-F37626)](https://jupyter.org/)
[![uv](https://img.shields.io/badge/Dependencies-uv-6B4FBB)](https://docs.astral.sh/uv/)

[English](README.md) · [한국어](README-ko.md) · [노트북 실행](#노트북-실행) · [전체 검증](#전체-실제-api-검증) · [공개 인덱스](https://github.com/jyje/pilot-openai-llm/blob/main/verification/README.md#published-verification-index)

<!-- verification:latest:start -->
**2/2** 사례 통과 · [최신 성공 CI](https://github.com/jyje/pilot-openai-llm/actions/runs/52426940584/attempts/1) · [공개 보고서](https://github.com/jyje/pilot-openai-llm/tree/verification/52426940584-1)
<!-- verification:latest:end -->

</div>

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

### GPT-6 Luna 실제 호출 결과 인용

**01 · Python 함수 스트리밍.** 입력은 `Python으로 1부터 10까지 출력하는 함수 만들어주세요`였습니다. Chat Completions 스트림이 반환한 코드입니다.

```python
def print_numbers():
    for i in range(1, 11):
        print(i)

print_numbers()
```

Responses 스트림도 텍스트 조각으로 최종 출력을 재구성할 수 있는지 확인했고, Python 함수에 `print`와 `range(1, 11)`이 들어 있는지 검증했습니다. [스트리밍 공개 기록](https://github.com/jyje/pilot-openai-llm/tree/verification/52426940584-1#case-01)

**02 · 일정 추론.** 입력에는 A가 B보다 먼저 실행되고 C가 4분 안에 끝나야 한다는 조건이 있었습니다. 작업 시간은 각각 3분, 5분, 2분입니다. 실제 응답은 기대한 순서와 최소 종료 시간에 일치했습니다.

```json
{"order":["C","A","B"],"finish_minute":10}
```

API가 반환한 reasoning 요약에서 인용했습니다.

> However, if A is before C, A runs from 0-3 and C misses the deadline. It seems the only viable order is C, A, then B, finishing by 10.

**증거가 부족했던 시도.** 앞선 일정 추론 CI에서 첫 두 요청에는 reasoning 요약이 돌아오지 않았습니다. 세 번째 요청에서 정답과 요약이 모두 확인된 뒤 통과했습니다. [일정 추론 공개 기록](https://github.com/jyje/pilot-openai-llm/tree/verification/52426940584-1#case-02) · [세 번 요청한 이전 CI](https://github.com/jyje/pilot-openai-llm/actions/runs/52424287288)
