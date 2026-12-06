import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi.testclient import TestClient

from app.main import app, KB_PATH

client = TestClient(app)

SAMPLE_MD = """# Topic: דינמיקה סיבובית
תנועה סיבובית של גופים קשיחים.
## Formula: τ = I * α
מומנט הכוח שווה למכפלת מומנט התמד בתאוצה הזוויתית.
### Example: Problem
Problem: דיסקה עם מומנט התמד I מסתובבת בתאוצה זוויתית α. מה המומנט?
- Step 1: זהה I ו-α
- Step 2: τ = I * α
### Tips
- יחידות: רדיאן לשניה.
"""


def test_health():
    assert client.get("/api/health").json() == {"status": "ok"}


def test_index_served():
    res = client.get("/")
    assert res.status_code == 200
    assert 'dir="rtl"' in res.text


def test_builtin_topics_listed():
    data = client.get("/api/topics").json()
    assert data["count"] >= 5
    ids = {t["id"] for t in data["topics"]}
    assert "newton_laws" in ids


def test_add_material_and_analyze():
    backup = KB_PATH.read_bytes() if KB_PATH.exists() else None
    try:
        res = client.post("/api/materials", data={"text": SAMPLE_MD})
        assert res.status_code == 200
        body = res.json()
        assert body["count"] >= 1

        res = client.post("/api/analyze", json={
            "text": "דיסקה מסתובבת בתאוצה זוויתית alpha עם מומנט התמד I",
            "level": "high_school",
        })
        assert res.status_code == 200
        data = res.json()
        assert data["detected"] is True
        assert data["hint"]
        assert len(data["steps"]) >= 3
    finally:
        if backup is not None:
            KB_PATH.write_bytes(backup)
        elif KB_PATH.exists():
            KB_PATH.unlink()


def test_analyze_detects_newton():
    res = client.post("/api/analyze", json={
        "text": "גוף עם מסה m עליו כוח net force F. מה התאוצה?",
        "level": "university",
    })
    data = res.json()
    assert data["detected"] is True
    assert data["topic_id"] == "newton_laws"
    assert data["level_label"] == "אוניברסיטה"


def test_analyze_empty_text():
    res = client.post("/api/analyze", json={"text": "   ", "level": "high_school"})
    assert res.status_code == 400


def test_bad_material_rejected():
    res = client.post("/api/materials", data={"text": "   "})
    assert res.status_code == 400
