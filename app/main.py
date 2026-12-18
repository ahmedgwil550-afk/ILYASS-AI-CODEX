from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

load_dotenv()

from app.services.agent import CodingAgent
from app.services.workspace import Workspace

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title="ILYASS AI CODEX", version="0.2.0")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

workspace = Workspace()
agent = CodingAgent(workspace)

class TaskRequest(BaseModel):
    task: str = Field(min_length=1, max_length=6000)

@app.get("/", response_class=HTMLResponse)
async def home():
    return (BASE_DIR / "templates" / "index.html").read_text(encoding="utf-8")

@app.get("/api/health")
async def health():
    return {
        "status": "ok",
        "name": "ILYASS AI CODEX",
        "version": app.version,
        "mode": agent.mode,
        "model_configured": agent.model.enabled,
    }

@app.get("/api/files")
async def list_files():
    return {"files": workspace.list_files()}

@app.post("/api/plan")
async def create_plan(payload: TaskRequest):
    return await agent.plan(payload.task)
