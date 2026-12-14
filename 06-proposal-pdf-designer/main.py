"""
Client Proposal PDF Designer (FastAPI)
Portfolio Demo #6 — Presentation & PDF Design
"""

from __future__ import annotations

import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from deck_builder import build_proposal_pdf, render_page_previews
from proposal_data import PROPOSALS, get_proposal_list

load_dotenv()

BASE_DIR = Path(__file__).parent
STATIC_DIR = BASE_DIR / "static"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

app = FastAPI(title="Client Proposal PDF Designer", version="1.0.0")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
app.mount("/output", StaticFiles(directory=OUTPUT_DIR), name="output")


class GenerateRequest(BaseModel):
    proposal_id: str


@app.get("/")
def serve_home():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/proposals")
def proposals() -> Dict[str, Any]:
    return {"proposals": get_proposal_list()}


@app.post("/api/generate")
def generate(payload: GenerateRequest) -> Dict[str, Any]:
    data = PROPOSALS.get(payload.proposal_id)
    if data is None:
        raise HTTPException(status_code=404, detail=f"Unknown proposal: {payload.proposal_id}")

    filename = f"{payload.proposal_id}.pdf"
    out_path = OUTPUT_DIR / filename
    build_proposal_pdf(data, out_path)
    pages = render_page_previews(out_path, OUTPUT_DIR / f"{payload.proposal_id}_pages")

    return {
        "ok": True,
        "proposal_id": payload.proposal_id,
        "title": data["title"],
        "client": data["client"]["company"],
        "total": data["investment"]["total"],
        "currency": data["currency"],
        "size_kb": round(out_path.stat().st_size / 1024, 1),
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "pdf_url": f"/output/{filename}",
        "download_url": f"/api/download/{payload.proposal_id}",
        "pages": [
            f"/output/{payload.proposal_id}_pages/{page.name}" for page in pages
        ],
    }


@app.get("/api/download/{proposal_id}")
def download(proposal_id: str):
    path = OUTPUT_DIR / f"{proposal_id}.pdf"
    if not path.exists():
        data = PROPOSALS.get(proposal_id)
        if data is None:
            raise HTTPException(status_code=404, detail="Proposal not found")
        build_proposal_pdf(data, path)
    return FileResponse(
        path,
        media_type="application/pdf",
        filename=f"proposal-{proposal_id}.pdf",
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "8506")),
    )
