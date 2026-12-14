"""
Conversion-First B2B SaaS Landing Page + Lead Capture API
Portfolio Demo #4 — Web Design
"""

from __future__ import annotations

import csv
import io
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, field_validator

load_dotenv()

BASE_DIR = Path(__file__).parent
STATIC_DIR = BASE_DIR / "static"
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)
REQUESTS_FILE = DATA_DIR / "demo_requests.json"

BRAND_NAME = os.getenv("BRAND_NAME", "Tempo Ops")

app = FastAPI(title=f"{BRAND_NAME} — Conversion Landing Page", version="1.0.0")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


def _seed() -> List[Dict[str, Any]]:
    """Two realistic demo requests so the counter and CSV export are never empty."""
    return [
        {
            "id": "DR-1001",
            "timestamp": "2026-12-13 14:22 UTC",
            "name": "Marcus Hale",
            "email": "marcus@haleplumbing.com",
            "company": "Hale Plumbing & HVAC",
            "team_size": "12-25 techs",
            "message": "We miss about 30% of after-hours calls. Can the dispatcher cover nights?",
            "source": "hero-cta",
        },
        {
            "id": "DR-1002",
            "timestamp": "2026-12-13 18:05 UTC",
            "name": "Priya Raman",
            "email": "priya@northgridfm.com",
            "company": "NorthGrid Facilities",
            "team_size": "60+ techs",
            "message": "Need the ROI sheet for a 60-tech rollout before our Monday review.",
            "source": "pricing-cta",
        },
    ]


def _load_requests() -> List[Dict[str, Any]]:
    if not REQUESTS_FILE.exists():
        seed = _seed()
        REQUESTS_FILE.write_text(json.dumps(seed, indent=2), encoding="utf-8")
        return seed
    return json.loads(REQUESTS_FILE.read_text(encoding="utf-8"))


def _save_request(record: Dict[str, Any]) -> Dict[str, Any]:
    rows = _load_requests()
    record["id"] = f"DR-{1001 + len(rows)}"
    rows.insert(0, record)
    REQUESTS_FILE.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    return record


class DemoRequest(BaseModel):
    name: str
    email: str
    company: str = ""
    team_size: str = ""
    message: str = ""
    source: str = "hero-cta"

    @field_validator("name", "email")
    @classmethod
    def _not_blank(cls, value: str) -> str:
        if not value or not value.strip():
            raise ValueError("This field is required")
        return value.strip()

    @field_validator("email")
    @classmethod
    def _looks_like_email(cls, value: str) -> str:
        if "@" not in value or "." not in value.split("@")[-1]:
            raise ValueError("Enter a valid work email")
        return value.lower()


@app.get("/")
def serve_home():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/config")
def config() -> Dict[str, Any]:
    return {"brand_name": BRAND_NAME, "headline": os.getenv("HERO_HEADLINE", "default")}


@app.get("/api/stats")
def stats() -> Dict[str, Any]:
    rows = _load_requests()
    return {
        "total_requests": len(rows),
        "last_request_at": rows[0]["timestamp"] if rows else None,
    }


@app.post("/api/demo-request")
def create_request(payload: DemoRequest) -> Dict[str, Any]:
    record = payload.model_dump()
    record["timestamp"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    saved = _save_request(record)
    return {
        "ok": True,
        "request": saved,
        "message": f"Thanks {saved['name']} — a 20-minute walkthrough link is on its way.",
    }


@app.get("/api/demo-requests")
def list_requests() -> Dict[str, Any]:
    return {"requests": _load_requests()}


@app.get("/api/demo-requests/export")
def export_requests():
    rows = _load_requests()
    buffer = io.StringIO()
    fields = ["id", "timestamp", "name", "email", "company", "team_size", "message", "source"]
    writer = csv.DictWriter(buffer, fieldnames=fields)
    writer.writeheader()
    for row in rows:
        writer.writerow({key: row.get(key, "") for key in fields})
    buffer.seek(0)
    return StreamingResponse(
        iter([buffer.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=demo_requests.csv"},
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "8504")),
    )
