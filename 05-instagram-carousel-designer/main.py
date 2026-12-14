"""
Instagram Carousel Design Generator (FastAPI)
Portfolio Demo #5 — Graphic & Social Media Design
"""

from __future__ import annotations

import io
import os
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from carousel_designer import THEMES, render_carousel
from content_presets import PRESETS, get_preset_list

load_dotenv()

BASE_DIR = Path(__file__).parent
STATIC_DIR = BASE_DIR / "static"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

app = FastAPI(title="Instagram Carousel Design Generator", version="1.0.0")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
app.mount("/output", StaticFiles(directory=OUTPUT_DIR), name="output")


class GenerateRequest(BaseModel):
    preset_id: str
    theme: str = "midnight"


def _render(preset_id: str, theme: str) -> Dict[str, Any]:
    if preset_id not in PRESETS:
        raise HTTPException(status_code=404, detail=f"Unknown preset: {preset_id}")
    if theme not in THEMES:
        raise HTTPException(status_code=400, detail=f"Unknown theme: {theme}")

    folder = f"{preset_id}_{theme}"
    out_dir = OUTPUT_DIR / folder
    slides: List[Dict[str, Any]] = render_carousel(PRESETS[preset_id], theme, out_dir)

    return {
        "preset_id": preset_id,
        "theme": theme,
        "theme_label": THEMES[theme]["label"],
        "folder": folder,
        "size": "1080 x 1350",
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "slides": [
            {**slide, "url": f"/output/{folder}/{slide['file']}"} for slide in slides
        ],
        "zip_url": f"/api/download/{preset_id}/{theme}",
    }


@app.get("/")
def serve_home():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/presets")
def presets() -> Dict[str, Any]:
    return {"presets": get_preset_list()}


@app.get("/api/themes")
def themes() -> Dict[str, Any]:
    return {
        "themes": [
            {"id": key, "label": value["label"], "accent": _hex(value["accent"])}
            for key, value in THEMES.items()
        ]
    }


@app.post("/api/generate")
def generate(payload: GenerateRequest) -> Dict[str, Any]:
    return _render(payload.preset_id, payload.theme)


@app.get("/api/download/{preset_id}/{theme}")
def download_zip(preset_id: str, theme: str):
    folder = OUTPUT_DIR / f"{preset_id}_{theme}"
    if not folder.exists():
        _render(preset_id, theme)

    files = sorted(folder.glob("*.png"))
    if not files:
        raise HTTPException(status_code=404, detail="No slides found. Generate first.")

    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for file in files:
            archive.write(file, arcname=file.name)
    buffer.seek(0)
    return StreamingResponse(
        buffer,
        media_type="application/zip",
        headers={"Content-Disposition": f"attachment; filename={preset_id}_{theme}.zip"},
    )


def _hex(rgb: tuple) -> str:
    return "#{:02x}{:02x}{:02x}".format(*rgb)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "8505")),
    )
