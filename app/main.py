from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, Literal

load_dotenv()

from app.services.agent import CodingAgent
from app.services.feedback import FeedbackStore
from app.services.workspace import Workspace
from scripts.benchmark import CASES, evaluate_responses

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title="ILYASS AI CODEX", version="0.3.0")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

workspace = Workspace()
agent = CodingAgent(workspace)
feedback = FeedbackStore()

class TaskRequest(BaseModel):
    task: str = Field(min_length=1, max_length=6000)

class EvaluationRequest(BaseModel):
    responses: dict[str, str] = Field(default_factory=dict)

class FeedbackRequest(BaseModel):
    task: str = Field(min_length=1, max_length=6000)
    response: str = Field(min_length=1, max_length=20000)
    rating: Literal["helpful", "needs_improvement"]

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

@app.post("/api/feedback")
async def save_feedback(payload: FeedbackRequest):
    return feedback.save(payload.task, payload.response, payload.rating)

@app.get("/api/learning/status")
async def learning_status():
    return feedback.learning_status()

@app.get("/api/evaluation/cases")
async def evaluation_cases():
    return {"cases": [{"id": case["id"], "task": case["task"]} for case in CASES]}

@app.post("/api/evaluation")
async def evaluate_model_responses(payload: EvaluationRequest):
    return evaluate_responses(payload.responses)
