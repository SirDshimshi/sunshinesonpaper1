import json
import threading
from pathlib import Path
from typing import Any

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from .markdown_parser import parse_multiple
from .tutor import analyze_problem

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
KB_PATH = DATA_DIR / "knowledge_base.json"
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="עוזר פיזיקה", version="0.1.0")
_lock = threading.Lock()


def load_knowledge_base() -> dict[str, Any]:
    with _lock:
        if KB_PATH.exists():
            return json.loads(KB_PATH.read_text(encoding="utf-8"))
    return {"topics": {}}


def save_knowledge_base(kb: dict[str, Any]) -> None:
    DATA_DIR.mkdir(exist_ok=True)
    with _lock:
        KB_PATH.write_text(json.dumps(kb, ensure_ascii=False, indent=2), encoding="utf-8")


class AnalyzeRequest(BaseModel):
    text: str
    level: str = "high_school"


class MaterialResponse(BaseModel):
    added: list[str]
    count: int


@app.get("/api/topics")
def list_topics() -> dict[str, Any]:
    kb = load_knowledge_base()
    topics = kb.get("topics", {})
    return {
        "count": len(topics),
        "topics": [
            {
                "id": tid,
                "title": t.get("title"),
                "level": t.get("level"),
                "formulas_count": len(t.get("formulas", [])),
                "examples_count": len(t.get("examples", [])),
            }
            for tid, t in topics.items()
        ],
    }


@app.get("/api/topics/{topic_id}")
def get_topic(topic_id: str) -> dict[str, Any]:
    kb = load_knowledge_base()
    topic = kb.get("topics", {}).get(topic_id)
    if not topic:
        raise HTTPException(status_code=404, detail="topic_not_found")
    return topic


@app.post("/api/materials", response_model=MaterialResponse)
async def add_material(text: str = Form(...)) -> MaterialResponse:
    try:
        parsed = parse_multiple(text)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    kb = load_knowledge_base()
    kb.setdefault("topics", {})
    added = []
    for topic in parsed:
        kb["topics"][topic["id"]] = {
            "title": topic["title"],
            "description": topic["description"],
            "formulas": topic["formulas"],
            "examples": topic["examples"],
            "tips": topic["tips"],
            "level": topic["level"],
        }
        added.append(topic["title"])
    save_knowledge_base(kb)
    return MaterialResponse(added=added, count=len(kb["topics"]))


@app.post("/api/materials/upload", response_model=MaterialResponse)
async def upload_material(file: UploadFile = File(...)) -> MaterialResponse:
    raw = await file.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="unsupported_encoding")
    try:
        parsed = parse_multiple(text)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    kb = load_knowledge_base()
    kb.setdefault("topics", {})
    added = []
    for topic in parsed:
        kb["topics"][topic["id"]] = {
            "title": topic["title"],
            "description": topic["description"],
            "formulas": topic["formulas"],
            "examples": topic["examples"],
            "tips": topic["tips"],
            "level": topic["level"],
        }
        added.append(topic["title"])
    save_knowledge_base(kb)
    return MaterialResponse(added=added, count=len(kb["topics"]))


@app.post("/api/analyze")
def analyze(req: AnalyzeRequest) -> dict[str, Any]:
    if not req.text or not req.text.strip():
        raise HTTPException(status_code=400, detail="empty_text")
    level = req.level if req.level in ("high_school", "university") else "high_school"
    return analyze_problem(req.text, load_knowledge_base(), level)


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")
