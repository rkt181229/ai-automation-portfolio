# 🎠 Instagram Carousel Designer (1080 × 1350 PNG)

A **graphic design engine with a UI**: pick a content preset and a brand theme, and the server renders a full 6-slide Instagram carousel as print-ready PNG files. No Canva, no manual layout.

## Business Impact
- **Brand-consistent at any volume:** every slide uses the same grid, margin, type scale and footer.
- **One change, whole set updates:** a theme is 8 colors. Change them and every slide re-renders in one second.
- **Agencies can resell this:** add a preset per client, render monthly carousels from one command.

## Layout Types
| Type | Use | Design |
|---|---|---|
| `hook` | Slide 1 | Kicker chip, 96 px headline, supporting line, "swipe →" cue |
| `point` | Middle slides | Oversized index number, headline, body in a rounded card |
| `stat` | Proof slide | 240 px metric in accent color, then the claim and the math |
| `quote` | Story slide | Renders as `point` layout for a calm, consistent page |
| `cta` | Last slide | Rounded panel, headline, body, fake button for the comment CTA |

## Themes
- **Midnight Signal** — dark navy with indigo accent (tech and AI)
- **Warm Paper** — cream with terracotta accent (wellness, dental, food)
- **Deep Forest** — dark green with lime accent (sustainability, outdoor)

## Quick Start

```bash
cp .env.example .env
pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8505
```

Open **http://127.0.0.1:8505**, choose a preset and theme, then press **Generate slides**.
Rendered PNGs go to `output/<preset>_<theme>/`.

## HTTP Routes
| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Designer UI |
| GET | `/api/presets` | Content presets and slide counts |
| GET | `/api/themes` | Theme names and accent colors |
| POST | `/api/generate` | Render all slides and return their URLs |
| GET | `/api/download/{preset}/{theme}` | Download the rendered set as a zip |
| GET | `/output/...` | Rendered PNG files |

## Files
```text
05-instagram-carousel-designer/
├── carousel_designer.py     # Themes, fonts, wrapping, 5 slide layouts
├── content_presets.py       # 2 ready carousels (AI agency, dental clinic)
├── main.py                  # FastAPI app + zip export
├── static/index.html        # Designer UI
├── output/                  # Rendered slides (created on first run)
├── .env.example
├── requirements.txt
└── README.md
```

## Notes
- Fonts resolve in this order: Segoe UI → Arial → DejaVu → Pillow default, so it runs on Windows, macOS and Linux.
- Copy, brands and metrics are illustrative demo content.
- To add a client carousel: copy a preset in `content_presets.py` and change the brand, handle and slides.
