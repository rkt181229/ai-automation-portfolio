"""
Instagram Carousel Design Engine (Pillow)
Renders 1080 x 1350 px slides from a content preset and a brand theme.
Portfolio Demo #5 — Graphic & Social Media Design
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
MARGIN = 82

# ── Brand themes ────────────────────────────────────────────────────────────────
THEMES: Dict[str, Dict[str, Any]] = {
    "midnight": {
        "label": "Midnight Signal",
        "bg_top": (11, 18, 32),
        "bg_bottom": (23, 32, 61),
        "surface": (24, 34, 58),
        "accent": (99, 102, 241),
        "accent_soft": (165, 180, 252),
        "text": (248, 250, 252),
        "muted": (148, 163, 184),
    },
    "paper": {
        "label": "Warm Paper",
        "bg_top": (250, 247, 242),
        "bg_bottom": (238, 232, 222),
        "surface": (255, 255, 255),
        "accent": (214, 78, 42),
        "accent_soft": (247, 178, 158),
        "text": (23, 20, 17),
        "muted": (120, 108, 96),
    },
    "forest": {
        "label": "Deep Forest",
        "bg_top": (11, 31, 23),
        "bg_bottom": (18, 53, 39),
        "surface": (23, 62, 46),
        "accent": (163, 230, 53),
        "accent_soft": (214, 245, 155),
        "text": (241, 250, 243),
        "muted": (150, 183, 165),
    },
}

FONT_CANDIDATES = {
    "bold": [
        "C:/Windows/Fonts/segoeuib.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    "regular": [
        "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arial.ttf",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ],
}

_FONT_CACHE: Dict[Tuple[str, int], ImageFont.FreeTypeFont] = {}


def load_font(size: int, weight: str = "bold") -> ImageFont.FreeTypeFont:
    """Return a usable TrueType font on Windows, macOS or Linux."""
    key = (weight, size)
    if key in _FONT_CACHE:
        return _FONT_CACHE[key]

    font: ImageFont.FreeTypeFont
    for path in FONT_CANDIDATES[weight]:
        if Path(path).exists():
            font = ImageFont.truetype(path, size)
            _FONT_CACHE[key] = font
            return font

    try:  # Pillow >= 10.1 can scale the built-in bitmap font
        font = ImageFont.load_default(size=size)
    except TypeError:  # pragma: no cover - very old Pillow
        font = ImageFont.load_default()
    _FONT_CACHE[key] = font
    return font


# ── Drawing helpers ─────────────────────────────────────────────────────────────
def gradient_background(theme: Dict[str, Any]) -> Image.Image:
    top, bottom = theme["bg_top"], theme["bg_bottom"]
    img = Image.new("RGB", (W, H), top)
    draw = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        color = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        draw.line([(0, y), (W, y)], fill=color)
    return img


def wrap_text(text: str, font: ImageFont.FreeTypeFont, max_width: int) -> List[str]:
    words = text.split()
    lines: List[str] = []
    current = ""
    for word in words:
        trial = f"{current} {word}".strip()
        width = font.getlength(trial)
        if width <= max_width or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_paragraph(
    draw: ImageDraw.ImageDraw,
    text: str,
    xy: Tuple[int, int],
    font: ImageFont.FreeTypeFont,
    fill: Tuple[int, int, int],
    max_width: int,
    line_gap: int = 12,
) -> int:
    x, y = xy
    line_height = font.size + line_gap
    for line in wrap_text(text, font, max_width):
        draw.text((x, y), line, font=font, fill=fill)
        y += line_height
    return y


def draw_chip(
    draw: ImageDraw.ImageDraw,
    text: str,
    xy: Tuple[int, int],
    font: ImageFont.FreeTypeFont,
    fill: Tuple[int, int, int],
    text_fill: Tuple[int, int, int],
    pad: Tuple[int, int] = (24, 12),
) -> None:
    x, y = xy
    w = font.getlength(text) + pad[0] * 2
    h = font.size + pad[1] * 2
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=fill)
    draw.text((x + pad[0], y + pad[1] - 2), text, font=font, fill=text_fill)


def draw_counter(
    draw: ImageDraw.ImageDraw, index: int, total: int, theme: Dict[str, Any]
) -> None:
    font = load_font(28, "bold")
    label = f"{index:02d} / {total:02d}"
    width = font.getlength(label)
    draw.text((W - MARGIN - width, 62), label, font=font, fill=theme["muted"])


def draw_footer(
    draw: ImageDraw.ImageDraw,
    brand: Dict[str, str],
    index: int,
    total: int,
    theme: Dict[str, Any],
) -> None:
    handle_font = load_font(28, "bold")
    draw.text((MARGIN, H - 88), brand["handle"], font=handle_font, fill=theme["muted"])

    dot_radius = 7
    gap = 26
    start_x = W - MARGIN - (total * gap) + gap // 2
    for i in range(total):
        center = (start_x + i * gap, H - 76)
        color = theme["accent"] if i == index - 1 else theme["surface"]
        draw.ellipse(
            [
                center[0] - dot_radius,
                center[1] - dot_radius,
                center[0] + dot_radius,
                center[1] + dot_radius,
            ],
            fill=color,
        )


def draw_brand(  # noqa: C901 - single small helper, kept flat for clarity
    draw: ImageDraw.ImageDraw, brand: Dict[str, str], theme: Dict[str, Any]
) -> None:
    font = load_font(30, "bold")
    draw_chip(
        draw,
        brand["name"],
        (MARGIN - 4, 54),
        font,
        theme["surface"],
        theme["text"],
        pad=(22, 12),
    )


# ── Slide layouts ───────────────────────────────────────────────────────────────
def render_hook(slide, theme, brand, index, total) -> Image.Image:
    img = gradient_background(theme)
    draw = ImageDraw.Draw(img)
    draw_brand(draw, brand, theme)
    draw_counter(draw, index, total, theme)

    # Soft accent orb behind the headline
    draw.ellipse([W - 380, 240, W + 120, 740], fill=theme["surface"])

    y = 250
    if slide.get("kicker"):
        draw_chip(
            draw,
            slide["kicker"].upper(),
            (MARGIN, y),
            load_font(26, "bold"),
            theme["accent"],
            theme["bg_top"],
            pad=(20, 10),
        )
        y += 82

    title_font = load_font(96, "bold")
    y = draw_paragraph(
        draw, slide["title"], (MARGIN, y), title_font, theme["text"], W - MARGIN * 2, 18
    )

    y += 40
    body_font = load_font(40, "regular")
    draw_paragraph(
        draw,
        slide["body"],
        (MARGIN, y),
        body_font,
        theme["muted"],
        W - MARGIN * 2 - 60,
        16,
    )

    draw.text(
        (MARGIN, H - 210),
        "swipe →",
        font=load_font(34, "bold"),
        fill=theme["accent_soft"],
    )
    draw_footer(draw, brand, index, total, theme)
    return img


def render_point(slide, theme, brand, index, total) -> Image.Image:
    img = gradient_background(theme)
    draw = ImageDraw.Draw(img)
    draw_brand(draw, brand, theme)
    draw_counter(draw, index, total, theme)

    # Big index number
    number_font = load_font(210, "bold")
    draw.text((MARGIN - 8, 150), f"{slide.get('number', index - 1):02d}", font=number_font, fill=theme["surface"])

    y = 440
    draw.rounded_rectangle(
        [MARGIN - 6, 396, MARGIN + 92, 404], radius=4, fill=theme["accent"]
    )

    title_font = load_font(68, "bold")
    y = draw_paragraph(
        draw, slide["title"], (MARGIN, y), title_font, theme["text"], W - MARGIN * 2, 14
    )

    y += 34
    card_top = y
    draw.rounded_rectangle(
        [MARGIN, card_top, W - MARGIN, card_top + 300], radius=28, fill=theme["surface"]
    )
    draw_paragraph(
        draw,
        slide["body"],
        (MARGIN + 34, card_top + 34),
        load_font(40, "regular"),
        theme["muted"],
        W - MARGIN * 2 - 68,
        16,
    )

    draw_footer(draw, brand, index, total, theme)
    return img


def render_stat(slide, theme, brand, index, total) -> Image.Image:
    img = gradient_background(theme)
    draw = ImageDraw.Draw(img)
    draw_brand(draw, brand, theme)
    draw_counter(draw, index, total, theme)

    if slide.get("kicker"):
        draw_chip(
            draw,
            slide["kicker"].upper(),
            (MARGIN, 210),
            load_font(26, "bold"),
            theme["surface"],
            theme["accent_soft"],
            pad=(20, 10),
        )

    stat_font = load_font(240, "bold")
    draw.text((MARGIN - 10, 300), slide["stat"], font=stat_font, fill=theme["accent"])

    y = draw_paragraph(
        draw,
        slide["title"],
        (MARGIN, 590),
        load_font(64, "bold"),
        theme["text"],
        W - MARGIN * 2,
        14,
    )

    y += 30
    draw_paragraph(
        draw,
        slide["body"],
        (MARGIN, y),
        load_font(38, "regular"),
        theme["muted"],
        W - MARGIN * 2 - 40,
        16,
    )

    draw_footer(draw, brand, index, total, theme)
    return img


def render_cta(slide, theme, brand, index, total) -> Image.Image:
    img = gradient_background(theme)
    draw = ImageDraw.Draw(img)
    draw_brand(draw, brand, theme)
    draw_counter(draw, index, total, theme)

    draw.rounded_rectangle(
        [MARGIN - 4, 260, W - MARGIN + 4, 980], radius=36, fill=theme["surface"]
    )

    y = 320
    if slide.get("kicker"):
        draw_chip(
            draw,
            slide["kicker"].upper(),
            (MARGIN + 36, y),
            load_font(26, "bold"),
            theme["accent"],
            theme["bg_top"],
            pad=(20, 10),
        )
        y += 90

    y = draw_paragraph(
        draw,
        slide["title"],
        (MARGIN + 36, y),
        load_font(74, "bold"),
        theme["text"],
        W - (MARGIN + 36) * 2,
        14,
    )

    y += 28
    draw_paragraph(
        draw,
        slide["body"],
        (MARGIN + 36, y),
        load_font(38, "regular"),
        theme["muted"],
        W - (MARGIN + 36) * 2,
        16,
    )

    # Fake CTA button
    btn_font = load_font(36, "bold")
    label = slide.get("button", "Send me the playbook")
    btn_w = btn_font.getlength(label) + 80
    draw.rounded_rectangle(
        [MARGIN + 36, 840, MARGIN + 36 + btn_w, 924], radius=42, fill=theme["accent"]
    )
    draw.text((MARGIN + 76, 862), label, font=btn_font, fill=theme["bg_top"])

    draw_footer(draw, brand, index, total, theme)
    return img


RENDERERS = {
    "hook": render_hook,
    "point": render_point,
    "stat": render_stat,
    "quote": render_point,
    "cta": render_cta,
}


def render_carousel(
    preset: Dict[str, Any], theme_name: str, out_dir: Path
) -> List[Dict[str, Any]]:
    """Render every slide of a preset into out_dir. Returns slide metadata."""
    if theme_name not in THEMES:
        raise ValueError(f"Unknown theme: {theme_name}")

    theme = THEMES[theme_name]
    out_dir.mkdir(parents=True, exist_ok=True)
    slides = preset["slides"]
    total = len(slides)
    results: List[Dict[str, Any]] = []

    for offset, slide in enumerate(slides, start=1):
        renderer = RENDERERS.get(slide.get("type", "point"), render_point)
        image = renderer(slide, theme, preset["brand"], offset, total)
        filename = f"slide_{offset:02d}.png"
        image.save(out_dir / filename, format="PNG", optimize=True)
        results.append(
            {
                "index": offset,
                "type": slide.get("type", "point"),
                "title": slide.get("title", ""),
                "file": filename,
            }
        )
    return results
