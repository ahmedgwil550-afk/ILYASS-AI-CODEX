# ILYASS AI CODEX

A cloud-friendly coding-agent foundation. The primary application is **FastAPI** with a lightweight browser interface.

## Current features (v0.3)
- FastAPI backend and browser UI.
- Lists and reads supported source files from `workspace/`.
- Sends bounded project excerpts to an OpenAI-compatible chat-completions endpoint.
- Demo mode works without a model endpoint.
- Saves helpful / needs-improvement ratings in a local SQLite feedback store.
- Excludes common secret files and oversized files from project context.
- Planning is read-only: no files are overwritten and no generated code is executed.

## Run locally or in a cloud workspace
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Open `http://localhost:8000`.

## Model configuration
Copy `.env.example` to `.env`, then set:
- `MODEL_BASE_URL`: OpenAI-compatible API base URL (usually ending in `/v1`).
- `MODEL_NAME`: model identifier accepted by that provider.
- `MODEL_API_KEY`: API key, if the provider requires one.

The app starts in demo mode when no model URL and model name are configured. Free services can change their limits and availability; no paid service is required to run the app in demo mode.

## Add a project
Place a project inside `workspace/`. Only supported text/source files are sent as context. Do not place credentials, private keys, personal data, or confidential code there unless you have permission to share it with the configured model.

## Learning and training preparation

- Feedback ratings are stored as evaluation signals; they do not update model weights.
- Check `GET /api/learning/status` for feedback counts and readiness.
- Run `python -m scripts.prepare_training_data` to export positive ratings into `data/training_candidates.jsonl`.
- Run `python -m scripts.evaluate_learning_data` to validate JSONL structure and review flags. This is a format check, not an accuracy or privacy guarantee.
- The export is only a candidate dataset. Review every row for correctness, privacy, and permission before any training.
- The exporter skips some common credential patterns, but automated scanning is not a guarantee that secrets or personal data are absent.
- The GitHub Actions pipeline runs tests, exports candidates from the CI feedback database, and checks dataset structure on every push/PR. CI feedback is ephemeral unless deliberately persisted; it is not a substitute for collecting real reviewed examples.
- No fine-tuning is started automatically. A suitable training-capable model/provider, sufficient reviewed examples, and an evaluation set are required.

## Coding benchmark

- `GET /api/evaluation/cases` lists deterministic benchmark tasks.
- `POST /api/evaluation` accepts a `responses` object keyed by case ID and returns per-case keyword coverage and an average score.
- The benchmark is a simple regression signal only. It does not establish factual correctness, security, or production readiness.
- Benchmark tasks and scoring rules live in `scripts/benchmark.py`; tests run in GitHub Actions.

## Feedback is not model training
Ratings are stored locally in `data/feedback.sqlite3` (or the path in `FEEDBACK_DB`). They create a dataset for later review; the model does **not** learn its weights automatically from feedback. Any future fine-tuning must use curated, permitted examples and evaluation.

## Safety and current limitations
- This version analyzes and plans; it does not edit project files or run shell commands.
- Project files are untrusted input. Review all model output.
- Do not expose API keys in screenshots, commits, or chat.
- A successful health check confirms the web server is running, not that a remote model is reachable.
- Do not add sensitive or confidential source code to a third-party model workspace.

## Tests
```bash
pytest -q
```

## Roadmap
1. Authorized GitHub repository import with least-privilege authorization.
2. Reviewable patch generation and explicit approval.
3. Sandboxed tests with strict resource limits.
4. Retrieval over project documentation.
5. Curated feedback dataset, evaluation, and optional fine-tuning.
