"""
Client Proposal PDF Builder (ReportLab)
Builds a branded multi-page A4 proposal: cover, executive summary, scope,
timeline, investment and next steps.
Portfolio Demo #6 — Presentation & PDF Design
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

import pymupdf

PAGE_W, PAGE_H = A4
MARGIN_X = 18 * mm
MARGIN_TOP = 26 * mm
MARGIN_BOTTOM = 20 * mm

INK = colors.HexColor("#0B1220")
NAVY = colors.HexColor("#111C33")
ACCENT = colors.HexColor("#4F46E5")
ACCENT_SOFT = colors.HexColor("#EEF2FF")
MUTED = colors.HexColor("#64748B")
LINE = colors.HexColor("#E2E8F0")
WHITE = colors.white


def _styles() -> Dict[str, ParagraphStyle]:
    base = getSampleStyleSheet()
    return {
        "h1": ParagraphStyle(
            "H1", parent=base["Heading1"], fontName="Helvetica-Bold", fontSize=19,
            leading=23, textColor=INK, spaceAfter=4, alignment=TA_LEFT,
        ),
        "h2": ParagraphStyle(
            "H2", parent=base["Heading2"], fontName="Helvetica-Bold", fontSize=10.5,
            leading=13, textColor=ACCENT, spaceBefore=12, spaceAfter=6,
        ),
        "body": ParagraphStyle(
            "Body", parent=base["BodyText"], fontName="Helvetica", fontSize=9.4,
            leading=14, textColor=colors.HexColor("#243044"), spaceAfter=7,
        ),
        "small": ParagraphStyle(
            "Small", parent=base["BodyText"], fontName="Helvetica", fontSize=8,
            leading=11, textColor=MUTED,
        ),
        "bullet": ParagraphStyle(
            "Bullet", parent=base["BodyText"], fontName="Helvetica", fontSize=9.4,
            leading=14, textColor=colors.HexColor("#243044"), spaceAfter=5,
            leftIndent=12, bulletIndent=2,
        ),
        "cell": ParagraphStyle(
            "Cell", parent=base["BodyText"], fontName="Helvetica", fontSize=8.6,
            leading=11.5, textColor=colors.HexColor("#243044"),
        ),
        "cell_bold": ParagraphStyle(
            "CellBold", parent=base["BodyText"], fontName="Helvetica-Bold", fontSize=8.6,
            leading=11.5, textColor=INK,
        ),
        "cell_head": ParagraphStyle(
            "CellHead", parent=base["BodyText"], fontName="Helvetica-Bold", fontSize=7.8,
            leading=10, textColor=WHITE,
        ),
        "cover_kicker": ParagraphStyle(
            "CoverKicker", parent=base["BodyText"], fontName="Helvetica-Bold", fontSize=9,
            leading=12, textColor=colors.HexColor("#A5B4FC"),
        ),
        "cover_title": ParagraphStyle(
            "CoverTitle", parent=base["Title"], fontName="Helvetica-Bold", fontSize=30,
            leading=35, textColor=WHITE,
        ),
        "cover_sub": ParagraphStyle(
            "CoverSub", parent=base["BodyText"], fontName="Helvetica", fontSize=11,
            leading=16, textColor=colors.HexColor("#CBD5E1"),
        ),
        "cover_meta": ParagraphStyle(
            "CoverMeta", parent=base["BodyText"], fontName="Helvetica", fontSize=9,
            leading=14, textColor=colors.HexColor("#E2E8F0"),
        ),
    }


def _draw_cover(canvas, data: Dict[str, Any], S: Dict[str, ParagraphStyle]) -> None:
    canvas.saveState()
    canvas.setFillColor(INK)
    canvas.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)

    # Accent band + soft block
    canvas.setFillColor(ACCENT)
    canvas.rect(0, PAGE_H - 12 * mm, PAGE_W, 12 * mm, stroke=0, fill=1)
    canvas.setFillColor(NAVY)
    canvas.rect(MARGIN_X, PAGE_H - 210 * mm, PAGE_W - MARGIN_X * 2, 150 * mm, stroke=0, fill=1)

    text = canvas.beginText()
    text.setTextOrigin(MARGIN_X + 8 * mm, PAGE_H - 40 * mm)
    text.setFillColor(colors.HexColor("#A5B4FC"))
    text.setFont("Helvetica-Bold", 9)
    text.textLine(data["brand"].upper())
    canvas.drawText(text)

    # Title
    title = Paragraph(data["title"], S["cover_title"])
    w, h = title.wrap(PAGE_W - MARGIN_X * 2 - 16 * mm, 120 * mm)
    title.drawOn(canvas, MARGIN_X + 8 * mm, PAGE_H - 52 * mm - h)

    sub = Paragraph(data["summary"], S["cover_sub"])
    w, h2 = sub.wrap(PAGE_W - MARGIN_X * 2 - 30 * mm, 60 * mm)
    sub.drawOn(canvas, MARGIN_X + 8 * mm, PAGE_H - 62 * mm - h - h2)

    # Prepared for block
    y = 92 * mm
    canvas.setFillColor(colors.HexColor("#A5B4FC"))
    canvas.setFont("Helvetica-Bold", 8)
    canvas.drawString(MARGIN_X + 8 * mm, y + 16 * mm, "PREPARED FOR")
    canvas.setFillColor(WHITE)
    canvas.setFont("Helvetica-Bold", 12)
    canvas.drawString(MARGIN_X + 8 * mm, y + 9 * mm, data["client"]["company"])
    canvas.setFillColor(colors.HexColor("#CBD5E1"))
    canvas.setFont("Helvetica", 9.5)
    canvas.drawString(MARGIN_X + 8 * mm, y + 3.5 * mm, f"{data['client']['name']} · {data['client']['role']}")

    # Quote / price highlight on the right
    box_x = PAGE_W - MARGIN_X - 62 * mm
    canvas.setFillColor(ACCENT)
    canvas.roundRect(box_x, y, 54 * mm, 26 * mm, 3 * mm, stroke=0, fill=1)
    canvas.setFillColor(WHITE)
    canvas.setFont("Helvetica-Bold", 7.6)
    canvas.drawString(box_x + 5.5 * mm, y + 20 * mm, "INVESTMENT")
    canvas.setFont("Helvetica-Bold", 20)
    canvas.drawString(box_x + 5.5 * mm, y + 12 * mm, f"{data['currency']}{data['investment']['total']:,}")
    canvas.setFont("Helvetica", 7.6)
    canvas.drawString(box_x + 5.5 * mm, y + 6.5 * mm, data["investment"]["total_label"])

    # Footer meta
    canvas.setFillColor(colors.HexColor("#94A3B8"))
    canvas.setFont("Helvetica", 8)
    canvas.drawString(MARGIN_X + 8 * mm, 26 * mm, data["brand"])
    canvas.drawRightString(
        PAGE_W - MARGIN_X - 8 * mm, 26 * mm, f"{data['date']} · Valid until {data['valid_until']}"
    )
    canvas.restoreState()


def _draw_page(canvas, doc, data: Dict[str, Any]) -> None:
    canvas.saveState()
    canvas.setFillColor(ACCENT)
    canvas.rect(0, PAGE_H - 5 * mm, PAGE_W, 5 * mm, stroke=0, fill=1)
    canvas.setFillColor(MUTED)
    canvas.setFont("Helvetica-Bold", 7.6)
    canvas.drawString(MARGIN_X, PAGE_H - 13 * mm, data["brand"].upper())
    canvas.setFont("Helvetica", 7.6)
    canvas.drawRightString(PAGE_W - MARGIN_X, PAGE_H - 13 * mm, data["client"]["company"])
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.6)
    canvas.line(MARGIN_X, PAGE_H - 15.5 * mm, PAGE_W - MARGIN_X, PAGE_H - 15.5 * mm)

    canvas.line(MARGIN_X, 16 * mm, PAGE_W - MARGIN_X, 16 * mm)
    canvas.setFont("Helvetica", 7.6)
    canvas.drawString(MARGIN_X, 10.5 * mm, f"{data['title']} — proposal")
    canvas.drawRightString(PAGE_W - MARGIN_X, 10.5 * mm, f"Page {canvas.getPageNumber()}")
    canvas.restoreState()


def _table(rows: List[List[Any]], widths: List[float], header: bool = True) -> Table:
    table = Table(rows, colWidths=widths, repeatRows=1 if header else 0)
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LINEBELOW", (0, 1), (-1, -1), 0.5, LINE),
        ("BOX", (0, 0), (-1, -1), 0.6, LINE),
    ]
    if header:
        style += [
            ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("BOX", (0, 0), (-1, 0), 0.6, NAVY),
        ]
    table.setStyle(TableStyle(style))
    return table


def build_proposal_pdf(data: Dict[str, Any], out_path: Path) -> Path:
    S = _styles()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    content_width = PAGE_W - MARGIN_X * 2

    frame = Frame(
        MARGIN_X, MARGIN_BOTTOM, content_width, PAGE_H - MARGIN_TOP - MARGIN_BOTTOM, id="body"
    )
    doc = BaseDocTemplate(
        str(out_path),
        pagesize=A4,
        leftMargin=MARGIN_X,
        rightMargin=MARGIN_X,
        topMargin=MARGIN_TOP,
        bottomMargin=MARGIN_BOTTOM,
        title=f"{data['title']} — Proposal",
        author=data["brand"],
        subject=f"Proposal for {data['client']['company']}",
    )
    doc.addPageTemplates(
        [
            PageTemplate(
                id="cover",
                frames=[frame],
                onPage=lambda canvas, doc: _draw_cover(canvas, data, S),
            ),
            PageTemplate(
                id="body",
                frames=[frame],
                onPage=lambda canvas, doc: _draw_page(canvas, doc, data),
            ),
        ]
    )

    # Page 1 uses the full-bleed cover template; every later page uses the body template.
    story: List[Any] = [Spacer(1, 1), NextPageTemplate("body"), PageBreak()]

    # ── Executive summary ────────────────────────────────────────────────────
    story.append(Paragraph("01 · Executive summary", S["h2"]))
    story.append(Paragraph(data["headline"], S["h1"]))
    for para in data["summary_paragraphs"]:
        story.append(Paragraph(para, S["body"]))

    metric_cells = []
    for metric in data["metrics"]:
        metric_cells.append(
            [
                Paragraph(metric["value"], S["cell_bold"]),
                Paragraph(metric["label"], S["small"]),
            ]
        )
    metrics_table = Table(
        [[cell[0] for cell in metric_cells], [cell[1] for cell in metric_cells]],
        colWidths=[content_width / len(metric_cells)] * len(metric_cells),
    )
    metrics_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), ACCENT_SOFT),
                ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#C7D2FE")),
                ("INNERGRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#C7D2FE")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, 0), 10),
                ("BOTTOMPADDING", (0, 1), (-1, 1), 10),
                ("TOPPADDING", (0, 1), (-1, 1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 0),
            ]
        )
    )
    story.append(metrics_table)
    story.append(Spacer(1, 8))

    # ── Scope ────────────────────────────────────────────────────────────────
    story.append(Paragraph("02 · Scope of work", S["h2"]))
    rows = [[
        Paragraph("Deliverable", S["cell_head"]),
        Paragraph("What you get", S["cell_head"]),
        Paragraph("Days", S["cell_head"]),
    ]]
    for item in data["scope"]:
        rows.append(
            [
                Paragraph(item["deliverable"], S["cell_bold"]),
                Paragraph(item["detail"], S["cell"]),
                Paragraph(str(item["days"]), S["cell"]),
            ]
        )
    story.append(_table(rows, [content_width * 0.28, content_width * 0.6, content_width * 0.12]))
    story.append(Spacer(1, 6))
    story.append(Paragraph(data["scope_note"], S["small"]))
    story.append(Spacer(1, 8))

    # ── Timeline ─────────────────────────────────────────────────────────────
    story.append(Paragraph("03 · Delivery timeline", S["h2"]))
    rows = [[
        Paragraph("Phase", S["cell_head"]),
        Paragraph("Work", S["cell_head"]),
        Paragraph("Outcome", S["cell_head"]),
    ]]
    for phase in data["timeline"]:
        rows.append(
            [
                Paragraph(phase["phase"], S["cell_bold"]),
                Paragraph(phase["work"], S["cell"]),
                Paragraph(phase["outcome"], S["cell"]),
            ]
        )
    story.append(_table(rows, [content_width * 0.17, content_width * 0.45, content_width * 0.38]))
    story.append(Spacer(1, 10))

    # ── Investment ───────────────────────────────────────────────────────────
    story.append(Paragraph("04 · Investment", S["h2"]))
    rows = [[
        Paragraph("Item", S["cell_head"]),
        Paragraph("Amount", S["cell_head"]),
    ]]
    for line_item in data["investment"]["items"]:
        rows.append(
            [
                Paragraph(line_item["name"], S["cell"]),
                Paragraph(f"{data['currency']}{line_item['amount']:,}", S["cell"]),
            ]
        )
    rows.append(
        [
            Paragraph("Total", S["cell_bold"]),
            Paragraph(f"{data['currency']}{data['investment']['total']:,}", S["cell_bold"]),
        ]
    )
    invest_table = _table(rows, [content_width * 0.78, content_width * 0.22])
    invest_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, len(rows) - 1), (-1, len(rows) - 1), ACCENT_SOFT),
                ("LINEABOVE", (0, len(rows) - 1), (-1, len(rows) - 1), 0.8, ACCENT),
            ]
        )
    )
    story.append(invest_table)
    story.append(Spacer(1, 6))
    story.append(Paragraph(data["investment"]["notes"], S["small"]))
    story.append(Spacer(1, 10))

    # ── Why us ───────────────────────────────────────────────────────────────
    story.append(Paragraph("05 · Why work with me", S["h2"]))
    for point in data["why_us"]:
        story.append(Paragraph(point, S["bullet"], bulletText="•"))

    # ── Next steps ───────────────────────────────────────────────────────────
    story.append(Paragraph("06 · Next steps", S["h2"]))
    for step in data["next_steps"]:
        story.append(Paragraph(step, S["bullet"], bulletText="→"))

    story.append(Spacer(1, 12))
    sign = Table(
        [[
            Paragraph(
                f"<b>{data['contact']['name']}</b><br/>{data['contact']['role']}<br/>"
                f"{data['contact']['email']}<br/>{data['contact']['site']}",
                S["body"],
            ),
            Paragraph(
                "<i>To accept, reply to this email with “Approved” and I will send the "
                "kickoff form the same day.</i>",
                S["small"],
            ),
        ]],
        colWidths=[content_width * 0.5, content_width * 0.5],
    )
    sign.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, 0), ACCENT_SOFT),
                ("BOX", (0, 0), (-1, -1), 0.6, LINE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                ("TOPPADDING", (0, 0), (-1, -1), 12),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
            ]
        )
    )
    story.append(sign)

    # Page 1 = cover, body starts on page 2
    doc.build(story)
    return out_path


def render_page_previews(pdf_path: Path, out_dir: Path, zoom: float = 1.7) -> List[Path]:
    """Render every PDF page to a PNG so the browser can preview it."""
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("page_*.png"):
        old.unlink()

    paths: List[Path] = []
    with pymupdf.open(pdf_path) as document:
        for number, page in enumerate(document, start=1):
            pixmap = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom))
            target = out_dir / f"page_{number:02d}.png"
            pixmap.save(target)
            paths.append(target)
    return paths
