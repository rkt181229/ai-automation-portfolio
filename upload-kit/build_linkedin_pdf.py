"""
Build a LinkedIn document-post PDF (6 slides, 1080 x 1350) from the rendered
carousel slides, so the post is a native document upload instead of 6 images.

Run from the repo root after generating slides in project 05:
    ./.venv/Scripts/python.exe upload-kit/build_linkedin_pdf.py
"""

from __future__ import annotations

from pathlib import Path

from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
SLIDES = ROOT / "05-instagram-carousel-designer" / "output" / "ai-agency_midnight"
TARGET = ROOT / "linkedin-assets" / "design_system_carousel_1080x1350.pdf"

WIDTH, HEIGHT = 1080, 1350


def build() -> Path:
    files = sorted(SLIDES.glob("slide_*.png"))
    if not files:
        raise SystemExit(
            "No slides found. Generate them first in project 05 "
            "(POST /api/generate with preset 'ai-agency', theme 'midnight')."
        )

    TARGET.parent.mkdir(parents=True, exist_ok=True)
    pdf = canvas.Canvas(str(TARGET), pagesize=(WIDTH, HEIGHT))
    for index, file in enumerate(files):
        pdf.drawImage(ImageReader(str(file)), 0, 0, width=WIDTH, height=HEIGHT)
        pdf.showPage()
        if index == 0:
            pdf.setTitle("Design System Carousel")
            pdf.setAuthor("Ravi Tanti")
    pdf.save()
    print(f"wrote {TARGET.relative_to(ROOT)} with {len(files)} pages")
    return TARGET


if __name__ == "__main__":
    build()
