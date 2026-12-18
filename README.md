# ILYASS AI CODEX

A zero-cost-first starter coding agent designed for cloud development.

## v0.1 capabilities
- Streamlit web interface.
- Reads source files from the local `workspace/` directory.
- Sends project context to an OpenAI-compatible chat-completions endpoint.
- Stores feedback in SQLite for later evaluation.
- Produces suggested changes only; it does not silently overwrite files or execute generated code.

## Run
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Configure the model endpoint, key, and model name in .env
streamlit run app.py
```

## Configuration
Set `MODEL_BASE_URL`, `MODEL_API_KEY`, and `MODEL_NAME` in `.env`.
Use a provider only if its current free-tier terms meet your needs. Never commit `.env`.

## Safety
Only put code you are comfortable sharing with the configured model in `workspace/`.
Review every suggested change before applying it. Do not put credentials, private keys, or personal data in the workspace.
This starter does not run shell commands or execute generated code.

## Roadmap
1. Authorized GitHub repository import.
2. Reviewable diff-based edits with explicit approval.
3. Sandboxed test execution.
4. Project documentation retrieval.
5. Curated training examples and evaluation before fine-tuning.
