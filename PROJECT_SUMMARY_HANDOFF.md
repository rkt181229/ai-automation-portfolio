# 📘 Master Portfolio, Systems & Freelance Handoff Summary

> **Purpose of this document:** Anyone — a developer, designer, virtual assistant, or AI agent — joining this workspace can read this single file and immediately understand the entire technical stack, brand positioning, live freelance profiles, media assets, launch commands, and next-step priorities without needing any prior conversation history.

**Owner:** Ravi Tanti (`New Delhi, Delhi, India`)  
**Workspace Root:** `D:\ai-freelance-portfolio`  
**Primary GitHub Repo:** https://github.com/rkt181229/ai-automation-portfolio  
**Last Updated:** 2026-12-14  

---

## 1. Brand Positioning & Core Offer

**Core Positioning:**  
*AI Automation & Chatbot Systems Builder | Web Design, Graphic Design, Instagram Carousels & High-Converting PDFs | Helping B2B Teams Automate Growth*

**Value Proposition:**  
Helps B2B founders, agencies, and service businesses save **15+ hours/week** by combining **client-owned AI automation systems** with **conversion-focused web & brand design** — delivered in **3–7 days** with clean documentation and **100% client ownership** (client's own API keys, n8n, and CRM accounts).

**Core Skills:**  
`AI Agent Development` · `Lead Generation` · `Chatbot Development` · `Workflow Automation` · `n8n` · `Python` · `API Integration` · `Web Design` · `Graphic Design` · `Social Media Design` · `Presentation & PDF Design`

**Every skill now has a shipped demo:** AI automation = projects 01–03, Web Design = 04, Graphic & Social Media Design = 05, Presentation & PDF Design = 06.

**Standard Pricing Benchmarks:**
- **Upwork Hourly Rate:** `$30.00/hr`
- **Contra Hourly Tier:** `$25 - $50/hr`
- **Fixed-Price Productized Services (Contra):**
  1. *Custom AI Lead Enrichment & Cold Outreach System* — **`$250`** (4-day delivery)
  2. *Custom RAG Website & Knowledge Base AI Chatbot* — **`$350`** (5-day delivery)
- **Fixed-Price Design Services (new, projects 04–06):**
  1. *Conversion-First Landing Page + Lead Form* — **`$450`** (5-day delivery)
  2. *Instagram Carousel Design System (6 slides + theme)* — **`$250`** (4-day delivery)
  3. *Branded Client Proposal PDF + template* — **`$350`** (3-day delivery)

---

## 2. Live Public Profiles & Portfolio URLs

### GitHub (Source Code & Docs)
- **Main Showcase Repository:** https://github.com/rkt181229/ai-automation-portfolio
- **Project 1 Folder:** https://github.com/rkt181229/ai-automation-portfolio/tree/main/01-ai-lead-gen-outreach-engine
- **Project 2 Folder:** https://github.com/rkt181229/ai-automation-portfolio/tree/main/02-custom-rag-ai-chatbot
- **Project 3 Folder:** https://github.com/rkt181229/ai-automation-portfolio/tree/main/03-n8n-workflow-automation-suite
- **Project 4 Folder:** https://github.com/rkt181229/ai-automation-portfolio/tree/main/04-conversion-landing-page
- **Project 5 Folder:** https://github.com/rkt181229/ai-automation-portfolio/tree/main/05-instagram-carousel-designer
- **Project 6 Folder:** https://github.com/rkt181229/ai-automation-portfolio/tree/main/06-proposal-pdf-designer

### Upwork (Profile + 3 Published Portfolio Projects with Screenshots, MP4s & GitHub Cards)
- **Profile URL:** https://www.upwork.com/freelancers/~019ee886e495077ad7
- **Published Portfolio Items (3/3):**
  1. *AI B2B Lead Enrichment & Personalized Cold Email Engine*
  2. *Custom RAG Knowledge Base & Lead-Capture AI Website Chatbot*
  3. *Automated Inbound Lead Triage & CRM Sync System (n8n + AI)*

### Contra (89% Profile Completion · 4 Portfolio Projects · 2 Fixed-Price Services · Featured Video)
- **Profile URL:** https://contra.com/ravi_kumar_tanti_ac476pqu/about
- **Work Tab:** https://contra.com/ravi_kumar_tanti_ac476pqu/work
- **Services Tab:** https://contra.com/ravi_kumar_tanti_ac476pqu/services
- **Published Portfolio Projects (4/4):**
  1. https://contra.com/p/b7m3ARcv-ai-b2-b-lead-enrichment-and-personalized-cold-email-engine
  2. https://contra.com/p/YlYMvQcX-custom-rag-knowledge-base-and-lead-capture-ai-website-chatbot
  3. https://contra.com/p/XUmUNsZB-automated-inbound-lead-triage-and-crm-sync-system-n8n-ai
  4. https://contra.com/p/YUPFsYLb-full-stack-b2-b-ai-automation-suite-outbound-rag-n8n
- **Published Fixed-Price Services (2/2):**
  1. https://contra.com/s/3Y2oOZF3-custom-ai-lead-enrichment-and-cold-outreach-system (`$250` · 4 days)
  2. https://contra.com/s/LZ7UWUM7-custom-rag-website-and-knowledge-base-ai-chatbot (`$350` · 5 days)

### LinkedIn (Overhauled Profile · Custom Banner · 5 Featured Items · 3 Projects · 25 Skills · Services Page)
- **Profile URL:** https://www.linkedin.com/in/ravi-kumar-tanti-869b07217/
- **Providing Services Page:** https://www.linkedin.com/services/page/71581434932a106773/

---

## 3. Workspace Folder Structure

```text
D:\ai-freelance-portfolio\
├── .venv\                                   # Shared Python 3.11 venv (ignored by git)
├── .gitignore                               # Blocks .env, .venv/, __pycache__/, node_modules/
├── README.md                                # Public GitHub portfolio showcase
├── PROJECT_SUMMARY_HANDOFF.md               # This master handoff guide
│
├── 01-ai-lead-gen-outreach-engine\          # Project 1 (Streamlit, port 8501)
│   ├── app.py                               # Streamlit KPI dashboard + CSV upload/export + copy inspector
│   ├── agent_pipeline.py                    # Multi-step AI agent (Demo Mock Mode + Gemini/OpenAI)
│   ├── data\sample_leads.csv                # 10 realistic B2B target companies
│   ├── .env.example
│   ├── requirements.txt
│   └── README.md
│
├── 02-custom-rag-ai-chatbot\                # Project 2 (FastAPI + Tailwind UI, port 8502)
│   ├── main.py                              # FastAPI server (see route list below)
│   ├── rag_engine.py                        # Pure-Python TF-IDF RAG + source citations + lead capture
│   ├── knowledge_presets.py                 # Multi-tenant presets: Apex Dental Studio & Skyline Realty
│   ├── static\index.html                    # Modern embeddable chat widget + Captured Leads Admin tab
│   ├── data\captured_leads.json             # Persisted captured leads store
│   ├── .env.example
│   ├── requirements.txt
│   └── README.md
│
├── 03-n8n-workflow-automation-suite\        # Project 3 (n8n JSON + FastAPI Simulator, port 8503)
│   ├── n8n-lead-triage-workflow.json        # Ready-to-import 10-node n8n workflow blueprint
│   │                                        # (a VIP-branch run executes 7 of the 10 nodes)
│   ├── main.py                              # FastAPI webhook dispatcher + local n8n simulator (see route list below)
│   ├── static\index.html                    # Client Inquiry Simulator + live node-by-node execution log
│   ├── data\execution_logs.json             # Persisted execution audit log
│   ├── .env.example
│   ├── requirements.txt
│   └── README.md                            # Includes Mermaid architecture diagram & ROI breakdown
│
├── 04-conversion-landing-page\              # Project 4 (FastAPI + static site, port 8504) — Web Design
│   ├── main.py                              # Serves the page + lead capture API (see route list below)
│   ├── static\index.html                    # Full landing page (9 sections, one CTA)
│   ├── static\styles.css                    # Design system + responsive grid
│   ├── static\app.js                        # Form submit, validation feedback, counter
│   ├── data\demo_requests.json              # Saved CTA form submissions (seeded with 2)
│   ├── .env.example
│   ├── requirements.txt
│   └── README.md
│
├── 05-instagram-carousel-designer\          # Project 5 (FastAPI + Pillow, port 8505) — Graphic & Social Design
│   ├── carousel_designer.py                 # 3 themes, font fallbacks, text wrap, 5 slide layouts
│   ├── content_presets.py                   # 2 carousels: AI agency + dental clinic
│   ├── main.py                              # Render API + zip download
│   ├── static\index.html                    # Designer UI with slide grid
│   ├── output\                              # Rendered 1080x1350 PNGs (git-ignored, created on run)
│   ├── .gitignore
│   ├── .env.example
│   ├── requirements.txt
│   └── README.md
│
├── 06-proposal-pdf-designer\                # Project 6 (FastAPI + ReportLab, port 8506) — PDF & Presentation
│   ├── deck_builder.py                      # Cover, tables, footer, page numbers + PyMuPDF page previews
│   ├── proposal_data.py                     # 2 full proposal presets with prices and timelines
│   ├── main.py                              # Build API + PDF download
│   ├── static\index.html                    # Designer UI with page-by-page preview
│   ├── output\                              # Generated PDFs + page PNGs (git-ignored)
│   ├── .gitignore
│   ├── .env.example
│   ├── requirements.txt
│   └── README.md
│
├── media\                                   # High-res screenshots + MP4/WebP demo recordings + PDF page PNGs
│   ├── 01-lead-gen-engine\                  # 3 PNGs + walkthrough MP4 & WebP
│   ├── 02-rag-chatbot\                      # 3 PNGs + walkthrough MP4 & WebP
│   ├── 03-n8n-automation\                   # 3 PNGs + walkthrough MP4 & WebP
│   ├── 04-conversion-landing-page\          # Full page + hero + pricing + CTA form
│   ├── 05-carousel-design\                  # 2 UI shots + 2 rendered slides (1080x1350)
│   └── 06-proposal-pdf\                     # UI shot + 3 rendered PDF pages
│
├── upload-kit\                              # Copy-paste listing text for Contra, Upwork, LinkedIn
│   ├── README.md                            # Order of images, steps per platform, 3 checks
│   ├── 04-landing-page.md
│   ├── 05-carousel-designer.md
│   └── 06-proposal-pdf.md
│
└── linkedin-assets\                         # Brand & design showcase assets (visually verified)
    ├── linkedin_cover_banner.png            # 1584 x 396 px LinkedIn cover banner
    ├── sample_ig_carousel.pdf               # 5-slide B2B AI agency carousel (1080 x 1350 px/slide)
    ├── carousel_slide_01..05.png            # Individual high-res carousel slide PNGs
    └── ai_automation_blueprint.pdf          # 3-page A4 executive playbook PDF
```

---

### 3.1 HTTP Routes (checked against the source)

**Project 2 — RAG Chatbot (`main.py`):**
| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Chat widget + Captured Leads admin UI |
| GET | `/api/config` | Demo mode / provider config for the UI |
| POST | `/api/session/reset` | Clear the current chat session |
| POST | `/api/upload-kb` | Add text to the knowledge base |
| POST | `/api/chat` | Grounded answer + source citations |
| GET | `/api/leads` | List captured leads |
| GET | `/api/leads/export` | Download captured leads |

**Project 3 — n8n Lead Triage (`main.py`):**
| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Inquiry simulator + live node trace UI |
| GET | `/api/config` | Demo mode / n8n webhook config for the UI |
| GET | `/api/workflow-json` | Download the n8n workflow JSON |
| GET | `/api/logs` | Read the execution audit log |
| POST | `/api/logs/clear` | Clear the execution audit log |
| POST | `/webhook/inbound-lead-triage` | Inbound lead webhook (same path as the n8n trigger) |
| POST | `/api/dispatch` | Run the simulator pipeline from the UI |

**Project 4 — Landing Page + Lead Capture (`main.py`):**
| Method | Route | Purpose |
|---|---|---|
| GET | `/` | The landing page |
| GET | `/api/config` | Brand config |
| GET | `/api/stats` | Request count + last request time |
| POST | `/api/demo-request` | Validate and save a CTA form submission |
| GET | `/api/demo-requests` | List saved requests |
| GET | `/api/demo-requests/export` | Download requests as CSV |

**Project 5 — Carousel Designer (`main.py`):**
| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Designer UI |
| GET | `/api/presets` | Content presets + slide counts |
| GET | `/api/themes` | Theme names + accent colors |
| POST | `/api/generate` | Render all slides, return their URLs |
| GET | `/api/download/{preset}/{theme}` | Download the slide set as a zip |

**Project 6 — Proposal PDF Designer (`main.py`):**
| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Designer UI |
| GET | `/api/proposals` | Proposal presets |
| POST | `/api/generate` | Build the PDF + PNG page previews |
| GET | `/api/download/{proposal_id}` | Download the built PDF |

---

## 4. How to Run All 3 Projects Locally (PowerShell)

All 3 apps default to **`DEMO_MODE=true`** so they run out-of-the-box with zero API keys or quota usage. To switch any app to live AI calls, copy `.env.example` → `.env`, set `DEMO_MODE=false`, and add `GEMINI_API_KEY` or `OPENAI_API_KEY`.

**Project 1 — AI B2B Lead Enrichment Engine (`http://127.0.0.1:8501`):**
```powershell
cd D:\ai-freelance-portfolio\01-ai-lead-gen-outreach-engine
..\.venv\Scripts\python.exe -m streamlit run app.py --server.port 8501
```

**Project 2 — Custom RAG Knowledge Base Chatbot (`http://127.0.0.1:8502`):**
```powershell
cd D:\ai-freelance-portfolio\02-custom-rag-ai-chatbot
..\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8502
```

**Project 3 — Automated Inbound Lead Triage & n8n Suite (`http://127.0.0.1:8503`):**
```powershell
cd D:\ai-freelance-portfolio\03-n8n-workflow-automation-suite
..\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8503
```

**Project 4 — Conversion Landing Page (`http://127.0.0.1:8504`):**
```powershell
cd D:\ai-freelance-portfolio\04-conversion-landing-page
..\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8504
```

**Project 5 — Instagram Carousel Designer (`http://127.0.0.1:8505`):**
```powershell
cd D:\ai-freelance-portfolio\05-instagram-carousel-designer
..\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8505
```

**Project 6 — Proposal PDF Designer (`http://127.0.0.1:8506`):**
```powershell
cd D:\ai-freelance-portfolio\06-proposal-pdf-designer
..\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8506
```

> Projects 04–06 need no API keys. Project 05 needs Pillow, project 06 needs ReportLab + PyMuPDF; both are in the shared `.venv`.

> **Note on `.venv` after drive move:** Always invoke tools via `..\.venv\Scripts\python.exe -m <module>` (rather than calling `.exe` wrappers directly) because the venv was moved from `C:` to `D:`.

---

## 5. Git & Security Conventions

- **Never commit secrets:** `.env`, `.venv/`, `__pycache__/`, and `node_modules/` are blocked by `.gitignore`. Always keep API keys in local `.env` files only.
- **GitHub Account:** Remote `origin` is `https://github.com/rkt181229/ai-automation-portfolio.git` (branch `main`, authenticated as GitHub user `rkt181229`).
- **Sync check:** run `git status` before you start. If it shows local changes, push them with `git add . && git commit -m "<what changed>" && git push` so GitHub matches this workspace.
- **Commit history:** `00cc410` = the 3 portfolio projects. The `linkedin-assets/` folder and this handoff file came in the commit after it.

---

## 6. Recommended Next Steps for Any Collaborator / Agent

1. **Contra Final 11% (Owner Action Only):** Complete **Verify identity & add a payout account** on Contra to reach 100% profile completion and unlock payment links.
2. **Upwork Growth:** Create 2–3 fixed-price **Upwork Project Catalog** offerings mirroring the Contra Services (`$250` Lead Gen Engine, `$350` RAG Chatbot, `$300` n8n Lead Triage Setup) and prepare reusable proposal templates linking directly to the GitHub demos and walkthrough MP4s.
3. **LinkedIn Content Launch:** Publish `linkedin-assets/sample_ig_carousel.pdf` as Ravi's first native LinkedIn Document post with a `"DM 'DEMO'"` CTA, and start connecting with B2B agency founders, SaaS RevOps leaders, and dental/real estate decision-makers.
4. **Client Delivery Workflow:** When a client hires Ravi for a custom build, clone the closest project folder (`01`–`06`) as a clean starter template, configure `DEMO_MODE=false` with the client's own Gemini/OpenAI/n8n credentials, customize branding/KB/CRM mappings, and deliver within 3–7 days.
5. **Post the 3 new design projects (owner action):** the code, screenshots, titles, descriptions, tags and prices for projects 04–06 are ready in `upload-kit/`. The posting itself must be done by Ravi, because it needs his Contra, Upwork and LinkedIn logins.
6. **Make the demos public (optional):** all apps run on `127.0.0.1`. Deploy 04–06 to a host (Render, Railway, Fly.io) to give clients clickable links instead of screenshots.
