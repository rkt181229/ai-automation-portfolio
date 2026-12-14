# 📄 Client Proposal & Executive PDF Designer

A **presentation and PDF design engine**. Pick a proposal preset and the server builds a branded, 6-section A4 PDF: cover page, executive summary, scope table, timeline, investment table, and next steps with a signature block.

## Business Impact
- **Send a proposal 20 minutes after the call,** not two days later.
- **Same brand, every time:** colors, type scale, table style and footer are code, not memory.
- **Editable in one file:** numbers, scope and copy live in `proposal_data.py`, so a new client is a copy-and-edit away.

## Deck Structure
| Page | Content |
|---|---|
| 1 — Cover | Full-bleed navy cover, title, one-line promise, client block, price box |
| 2 | 01 Executive summary + 4 headline metrics |
| 3 | 02 Scope of work table (deliverable, detail, days) |
| 3–4 | 03 Delivery timeline table (phase, work, outcome) |
| 4 | 04 Investment table with total row and payment notes |
| 4–5 | 05 Why work with me + 06 Next steps + signature block |

Every page carries a thin accent bar, brand line, client name and page number.

## Quick Start

```bash
cp .env.example .env
pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8506
```

Open **http://127.0.0.1:8506**, choose a proposal and press **Build the PDF**. The server builds the PDF, renders each page to PNG with PyMuPDF, and shows the pages in the preview panel. The PDF itself downloads from the button under the title.

## HTTP Routes
| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Designer UI |
| GET | `/api/proposals` | Proposal presets |
| POST | `/api/generate` | Build the PDF, render PNG page previews, return both |
| GET | `/api/download/{proposal_id}` | Download the built PDF |
| GET | `/output/...` | Generated PDF files |

## Files
```text
06-proposal-pdf-designer/
├── deck_builder.py      # ReportLab layout + PyMuPDF page-previews
├── proposal_data.py     # 2 full proposal presets (lead-gen engine, RAG chatbot)
├── main.py              # FastAPI app + PDF download
├── static/index.html    # Designer UI with inline PDF preview
├── output/              # Generated PDFs (created on first run)
├── .env.example
├── requirements.txt
└── README.md
```

## Notes
- Client names, prices and timelines are illustrative demo content.
- To make a new proposal: copy a preset in `proposal_data.py` and change the client, scope, timeline and investment.
