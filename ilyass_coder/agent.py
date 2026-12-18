import os
from pathlib import Path
from .model import ModelClient
from .project import collect_project_context, list_project_files

SYSTEM_PROMPT = """You are ILYASS AI CODEX, a careful software engineering assistant.
Analyze the supplied project context and answer the user's task.
Be explicit about evidence, assumptions, risks, and tests.
When proposing edits, show complete replacement snippets or unified-diff-style patches.
Do not claim to have changed files or run tests. This version is read-only and suggestions require human review.
Never request or expose passwords, API keys, private keys, or other secrets."""

class CodingAgent:
    def __init__(self, workspace: Path):
        self.workspace = workspace.resolve()
        self.client = ModelClient()
        self.max_chars = int(os.getenv("MAX_CONTEXT_CHARS", "30000"))

    def list_files(self):
        return list_project_files(self.workspace)

    def analyze(self, task: str):
        context = collect_project_context(self.workspace, self.max_chars)
        if not context:
            context = "[The workspace is currently empty.]"
        return self.client.chat([
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"USER TASK:\\n{task}\\n\\nPROJECT CONTEXT:\\n{context}"},
        ])
