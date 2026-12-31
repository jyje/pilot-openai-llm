<div align="center">

# Pilot OpenAI LLM

Stream Python code and verify structured scheduling answers and API-provided reasoning summaries.

[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB)](https://www.python.org/)
[![OpenAI model](https://img.shields.io/badge/OpenAI-gpt--6--luna-10A37F)](https://developers.openai.com/api/docs/models/gpt-6-luna)
[![Jupyter](https://img.shields.io/badge/Notebooks-Jupyter-F37626)](https://jupyter.org/)
[![uv](https://img.shields.io/badge/Dependencies-uv-6B4FBB)](https://docs.astral.sh/uv/)

[English](README.md) · [한국어](README-ko.md) · [Run the notebook](#run-the-notebook) · [Full verification](#full-live-verification) · [Public index](https://github.com/jyje/pilot-openai-llm/blob/main/verification/README.md#published-verification-index)

<!-- verification:latest:start -->
**2/2** scenarios passed · [Latest successful CI](https://github.com/jyje/pilot-openai-llm/actions/runs/52426940584/attempts/1) · [Public report](https://github.com/jyje/pilot-openai-llm/tree/verification/52426940584-1)
<!-- verification:latest:end -->

</div>

The [sample notebook](notebooks/main.ipynb) streams a chat completion with the official OpenAI Python SDK. It uses a Korean prompt that asks for a Python function to print the numbers from 1 to 10.

## Run the notebook

From the repository root, create a virtual environment and install the notebook dependencies.

```sh
uv venv
uv pip install -r requirements-seed.txt jupyterlab
```

If you already have a `notebooks/.env` symlink, use it as-is. Otherwise, copy `notebooks/sample.env` to `notebooks/.env` and set `OPENAI_API_KEY` in your local copy. The notebook defaults to `gpt-6-luna` on the OpenAI API. Set `OPENAI_MODEL` to select another model. For a local OpenAI-compatible endpoint, also set `OPENAI_BASE_URL`.

Start JupyterLab and open `main.ipynb`.

```sh
.venv/bin/jupyter lab notebooks
```

## Verify live inference

Run `.venv/bin/python verify_inference.py` from the repository root. The script calls the Responses API with a fixed scheduling problem and checks the answer and the API-provided reasoning summary. Set `INFERENCE_REPORT` to a file path to save the JSON result.

The [OpenAI live inference workflow](https://github.com/jyje/pilot-openai-llm/actions/workflows/inference.yml) uses the `OPENAI_API_KEY` Actions secret. The run summary shows the input, reasoning summary, output, expected answer, and token usage. Download `inference-report` for the JSON result.

## Full live verification

[GitHub Actions](https://github.com/jyje/pilot-openai-llm/actions/workflows/live-verification.yml) runs all 2 cases against the live OpenAI API. Each run summary links to a permanent public report with the complete input, observed response, reasoning-summary availability, and acceptance criteria.

The earlier run covered [scheduling inference only](https://github.com/jyje/pilot-openai-llm/actions/runs/52424287288). The full workflow repeats every case with the same evidence format. [Verification method](https://github.com/jyje/pilot-openai-llm/tree/main/verification)

### Results from live GPT-6 Luna calls

**01 · Streamed Python function.** The input was `Python으로 1부터 10까지 출력하는 함수 만들어주세요`. The Chat Completions stream returned the following code.

```python
def print_numbers():
    for i in range(1, 11):
        print(i)

print_numbers()
```

The Responses stream was also checked for reconstruction from text deltas and for a Python function containing `print` and `range(1, 11)`. [Streaming evidence](https://github.com/jyje/pilot-openai-llm/tree/verification/52426940584-1#case-01)

**02 · Scheduling.** The input requires A before B and C finished by minute four, with durations of three, five, and two minutes. The actual output matched the expected order and minimum finish time.

```json
{"order":["C","A","B"],"finish_minute":10}
```

The API-provided reasoning summary included this explanation.

> However, if A is before C, A runs from 0-3 and C misses the deadline. It seems the only viable order is C, A, then B, finishing by 10.

**Incomplete evidence sample.** An earlier scheduling CI run requested reasoning summaries three times. The first two attempts did not return a summary. The third did, so the run passed only after both the expected answer and a summary were present. [Scheduling evidence](https://github.com/jyje/pilot-openai-llm/tree/verification/52426940584-1#case-02) · [Earlier three-attempt CI](https://github.com/jyje/pilot-openai-llm/actions/runs/52424287288)
