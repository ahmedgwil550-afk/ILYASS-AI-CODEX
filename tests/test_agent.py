from app.services.agent import CodingAgent
from app.services.workspace import Workspace

class FakeModel:
    enabled = True

    async def chat(self, system, user):
        self.system = system
        self.user = user
        return "Plan based on project context."

def test_agent_includes_source_content(tmp_path, monkeypatch):
    (tmp_path / "sample.py").write_text("def answer(): return 42", encoding="utf-8")
    monkeypatch.setenv("WORKSPACE_ROOT", str(tmp_path))
    workspace = Workspace()
    agent = CodingAgent(workspace)
    fake = FakeModel()
    agent.model = fake

    import asyncio
    result = asyncio.run(agent.plan("Explain this project"))

    assert "sample.py" in fake.user
    assert "def answer(): return 42" in fake.user
    assert result["plan"] == "Plan based on project context."
    assert "no files were modified" in result["notice"].lower()
