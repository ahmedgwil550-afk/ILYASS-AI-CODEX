# ILYASS AI CODEX

A free-first, human-supervised AI coding agent starter.

## What works in v0.1
- FastAPI web interface.
- Workspace file discovery and safe text-file reading.
- Task planning using a configured OpenAI-compatible model endpoint.
- Demo mode when no model endpoint is configured.
- No automatic shell execution and no silent file modifications.

## Run locally
Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000.

## Configure a model
Set `MODEL_BASE_URL`, `MODEL_NAME`, and optionally `MODEL_API_KEY` in `.env`.
Use an OpenAI-compatible `/chat/completions` endpoint. Never commit secrets.

## Workspace
Set `WORKSPACE_ROOT` to the project folder to inspect. The agent reads supported text files only. It does not execute commands or apply changes in this starter version.

## iPhone-first development
Use GitHub Codespaces in Safari to run the project in the cloud. Free usage has quotas and may not always be available.

## Roadmap
1. GitHub repository read integration with explicit authorization.
2. Human-reviewed patch generation and apply/revert.
3. Sandboxed test execution with strict command/resource limits.
4. Searchable project memory (RAG) with source references.
5. Evaluation suite and curated examples before fine-tuning.
