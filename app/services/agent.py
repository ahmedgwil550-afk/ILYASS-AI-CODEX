from app.services.model import ModelClient
from app.services.workspace import Workspace

SYSTEM_PROMPT = (
    "You are ILYASS AI CODEX, a careful software engineering assistant. "
    "Analyze the task and the available file list. Return a practical plan, "
    "likely files, risks, and suggested tests. Do not claim to have changed "
    "files. Do not ask for secrets. Human approval is required for changes."
)


class CodingAgent:
    def __init__(self, workspace: Workspace):
        self.workspace = workspace
        self.model = ModelClient()
        self.mode = "model" if self.model.enabled else "demo"

    async def plan(self, task: str):
        task = task.strip()
        if not task:
            return {"error": "Please describe the coding task."}
        files = self.workspace.list_files()
        prompt = (
            f"Task:\n{task}\n\nWorkspace files (up to 250):\n"
            + ("\n".join(files) if files else "(Workspace is empty.)")
        )
        result = await self.model.chat(SYSTEM_PROMPT, prompt)
        return {
            "mode": self.mode,
            "task": task,
            "workspace_files": files,
            "plan": result,
            "notice": "No files were modified. Review proposed changes before applying them.",
        }
