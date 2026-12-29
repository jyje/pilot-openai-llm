# Pilot OpenAI LLM

[English](README.md) · [한국어](README-ko.md)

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
