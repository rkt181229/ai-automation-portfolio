# 🖥️ Conversion-First B2B Landing Page + Lead Capture API

A **conversion-focused landing page** for a B2B service business, with a working lead-capture backend. Built to show page structure, copy hierarchy and design craft — not just visuals.

Fictional brand used for the demo: **Tempo Ops** (AI dispatch for field service teams).

## Business Impact
- **One job per section:** hero promise → proof → problem cost → flow → social proof → pricing → objection handling → CTA.
- **A real form, not a picture:** every CTA submission is validated, saved and exportable to CSV, so the owner can follow up the same day.
- **Mobile first:** the layout collapses to one column under 900 px and the CTA buttons go full width under 560 px.

## What Is Inside
| Section | Job it does |
|---|---|
| Hero + live queue mock | States the lost-revenue problem and the promise in one screen |
| Logo strip | Borrowed trust from named customer segments |
| Problem cards | Prices the pain (27% missed calls, $412 per job) |
| 3-step flow | Removes the "sounds complicated" objection |
| Testimonial | Owner voice, with team size for credibility |
| 3-tier pricing | Flat monthly rate, one "Most popular" anchor |
| FAQ | Answers the four questions buyers always ask |
| CTA + form | One action, short form, instant confirmation |

## Quick Start

```bash
cp .env.example .env
pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8504
```

Open **http://127.0.0.1:8504**.

## HTTP Routes
| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Landing page |
| GET | `/api/config` | Brand config for the page |
| GET | `/api/stats` | Request count + last request time |
| POST | `/api/demo-request` | Validate and save a CTA form submission |
| GET | `/api/demo-requests` | List all saved requests |
| GET | `/api/demo-requests/export` | Download all requests as CSV |

## Files
```text
04-conversion-landing-page/
├── main.py                  # FastAPI app + lead capture endpoints
├── static/index.html        # Full landing page markup
├── static/styles.css        # Design system, responsive grid, dark hero panel
├── static/app.js            # Form submit, validation feedback, counter
├── data/demo_requests.json  # Saved CTA submissions (seeded with 2)
├── .env.example
├── requirements.txt
└── README.md
```

## Notes
- The brand, quotes, logos and metrics are illustrative demo content.
- To rebrand: change `BRAND_NAME` in `.env`, then edit the copy in `static/index.html`.
