"""
Build platform-sized cover images for Contra, Upwork and LinkedIn uploads.

Run from the repo root:
    ./.venv/Scripts/python.exe upload-kit/build_covers.py
"""

from __future__ import annotations

from pathlib import Path
from typing import Tuple

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent / "images"
OUT.mkdir(exist_ok=True)

BG = (11, 18, 32)
CARD = (17, 28, 51)
ACCENT = (99, 102, 241)
ACCENT_SOFT = (165, 180, 252)
TEXT = (248, 250, 252)
MUTED = (148, 163, 184)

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


def font(size: int, weight: str = "bold"):
    for candidate in FONT_CANDIDATES[weight]:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    try:
        return ImageFont.load_default(size=size)
    except TypeError:  # pragma: no cover
        return ImageFont.load_default()


def wrap(text: str, face, max_width: int) -> list[str]:
    lines, current = [], ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if face.getlength(trial) <= max_width or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def cover_fit(image: Image.Image, width: int, height: int) -> Image.Image:
    """Scale to fill the box, then centre-crop."""
    src_ratio = image.width / image.height
    target_ratio = width / height
    if src_ratio > target_ratio:
        new_h = height
        new_w = int(height * src_ratio)
    else:
        new_w = width
        new_h = int(width / src_ratio)
    resized = image.resize((new_w, new_h), Image.LANCZOS)
    left = (new_w - width) // 2
    top = (new_h - height) // 2
    return resized.crop((left, top, left + width, top + height))


def rounded(image: Image.Image, radius: int) -> Image.Image:
    mask = Image.new("L", image.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, image.width, image.height], radius=radius, fill=255)
    out = image.convert("RGB").copy()
    out.putalpha(mask)
    return out


def build(
    shot: Path,
    kicker: str,
    title: str,
    size: Tuple[int, int],
    name: str,
    bullets: Tuple[str, ...] = (),
) -> Path:
    w, h = size
    canvas = Image.new("RGB", (w, h), BG)
    draw = ImageDraw.Draw(canvas)

    # Accent bar + soft glow block
    draw.rectangle([0, 0, w, 8], fill=ACCENT)
    draw.rectangle([0, 0, int(w * 0.45), h], fill=(13, 21, 38))

    pad = int(w * 0.05)
    kicker_font = font(int(h * 0.030), "bold")
    title_font = font(int(h * 0.052), "bold")
    bullet_font = font(int(h * 0.032), "regular")
    foot_font = font(int(h * 0.026), "regular")

    draw.text((pad, int(h * 0.11)), kicker.upper(), font=kicker_font, fill=ACCENT_SOFT)

    y = int(h * 0.18)
    for line in wrap(title, title_font, int(w * 0.40)):
        draw.text((pad, y), line, font=title_font, fill=TEXT)
        y += int(h * 0.066)

    y += int(h * 0.05)
    for bullet in bullets:
        draw.ellipse([pad, y + int(h * 0.014), pad + 7, y + int(h * 0.014) + 7], fill=ACCENT)
        draw.text((pad + int(w * 0.020), y), bullet, font=bullet_font, fill=MUTED)
        y += int(h * 0.055)

    # Screenshot card on the right
    shot_img = Image.open(shot)
    card_w = int(w * 0.40)
    card_h = int(h * 0.62)
    card = rounded(cover_fit(shot_img, card_w, card_h), 18)

    card_x = w - card_w - pad
    card_y = (h - card_h) // 2
    shadow = Image.new("RGBA", (card_w + 40, card_h + 40), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        [20, 20, card_w + 20, card_h + 20], radius=18, fill=(0, 0, 0, 90)
    )
    canvas.paste(Image.new("RGB", shadow.size, BG), (card_x - 20, card_y - 20))
    canvas.paste(card, (card_x, card_y), card)
    draw.rounded_rectangle(
        [card_x, card_y, card_x + card_w, card_y + card_h],
        radius=18,
        outline=(148, 163, 184),
        width=1,
    )

    draw.text(
        (pad, h - int(h * 0.09)),
        "github.com/rkt181229/ai-automation-portfolio",
        font=foot_font,
        fill=MUTED,
    )

    target = OUT / name
    canvas.save(target, format="PNG", optimize=True)
    print("wrote", target.relative_to(ROOT), f"{w}x{h}")
    return target


PROJECTS = [
    (
        "04-conversion-landing-page",
        "media/04-conversion-landing-page/01_hero_and_queue.png",
        "Web Design",
        "Landing pages built to book demos",
        ("9 sections, one clear CTA", "Working form + CSV export", "Responsive to 390 px"),
    ),
    (
        "05-carousel-design",
        "media/05-carousel-design/01_designer_ui_ai_agency_midnight.png",
        "Social Design",
        "Instagram carousels from one content file",
        ("6 slides at 1080 x 1350", "5 layouts, 3 brand themes", "One-click zip download"),
    ),
    (
        "06-proposal-pdf",
        "media/06-proposal-pdf/01_designer_ui_pdf_preview.png",
        "PDF Design",
        "Proposals that look like a 20-person firm",
        ("Cover + 6 sections, A4", "Scope, timeline, pricing tables", "Rebuild in one click"),
    ),
]

for slug, shot, kicker, title, bullets in PROJECTS:
    number = slug.split("-")[0]
    build(
        ROOT / shot, kicker, title, (1000, 750), f"{number}_upwork_1000x750.png", bullets
    )
    build(
        ROOT / shot, kicker, title, (1920, 1080), f"{number}_contra_1920x1080.png", bullets
    )
