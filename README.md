# ⚡ AI Automation, Lead Generation & Custom Chatbot Portfolio

**By Ravi Tanti** — *AI Lead Gen & Custom Chatbot Systems Builder | Automated Outreach & Support Workflows*

A production-grade portfolio of **6 end-to-end systems**: 3 AI automation builds that save B2B teams **15+ hours/week**, and 3 design builds (web, social and PDF) that make the offer look as good as it works.

> **100% Client-Owned Architecture:** Every AI project runs cleanly out-of-the-box in **`DEMO_MODE=true`** (zero API quota required for evaluation) and toggles seamlessly to live **Google Gemini** or **OpenAI** APIs on your own keys. The design projects need no keys at all.

---

## Portfolio Projects Overview

| # | Project | Business Use Case | Core Tech Stack | Folder |
| :-: | :--- | :--- | :--- | :--- |
| **01** | **AI B2B Lead Enrichment & Hyper-Personalized Cold Email Engine** | B2B Marketing Agencies & SaaS Outbound Sales | Python, Streamlit, Pandas, Gemini / OpenAI API | [`01-ai-lead-gen-outreach-engine`](./01-ai-lead-gen-outreach-engine) |
| **02** | **Custom RAG Knowledge Base & Lead-Capture Website Chatbot** | Luxury Real Estate & Dental Clinic 24/7 Support + Booking | Python, FastAPI, RAG (TF-IDF + `pypdf`), TailwindCSS, Gemini / OpenAI API | [`02-custom-rag-ai-chatbot`](./02-custom-rag-ai-chatbot) |
| **03** | **Automated Inbound Lead Triage & CRM Sync System** | Automated Inbound Qualification, Slack VIP Alerts, CRM & Gmail Sync | n8n Workflow JSON, Python, FastAPI, Webhooks, Google Sheets / Slack / Gmail | [`03-n8n-workflow-automation-suite`](./03-n8n-workflow-automation-suite) |
| **04** | **Conversion-First B2B Landing Page + Lead Capture API** | Web design that turns ad clicks into booked demos | HTML, CSS, JavaScript, FastAPI, responsive grid | [`04-conversion-landing-page`](./04-conversion-landing-page) |
| **05** | **Instagram Carousel Designer (1080 × 1350 PNG)** | Graphic & social media design at volume, one theme per client | Python, Pillow, FastAPI, 5 slide layouts, 3 brand themes | [`05-instagram-carousel-designer`](./05-instagram-carousel-designer) |
| **06** | **Client Proposal & Executive PDF Designer** | Presentation & PDF design: branded A4 proposals in one click | Python, ReportLab, PyMuPDF, FastAPI, 6-section deck | [`06-proposal-pdf-designer`](./06-proposal-pdf-designer) |

---

## 1. AI B2B Lead Enrichment & Hyper-Personalized Cold Email Engine
📂 **Folder:** [`01-ai-lead-gen-outreach-engine`](./01-ai-lead-gen-outreach-engine)

- **Problem Solved:** SDRs and agencies spend 2+ hours/day manually researching prospects and writing personalized first-touch emails.
- **What It Does:**
  - Upload any B2B CSV (or test with the built-in 10-company B2B sample dataset).
  - Multi-step AI Agent pipeline extracts company niche & pain points, calculates a structured **1–10 ICP Fit Score**, and generates a **Cold Email**, **≤300-char LinkedIn Connection Note**, and **Day-4 Follow-Up**.
  - Live KPI dashboard (Total Leads, High-Intent Leads, Avg ICP Score) + one-click enriched CSV export for Instantly, Smartlead, or HubSpot.

![AI Lead Enrichment Dashboard](./media/01-lead-gen-engine/02_enriched_leads_and_kpis.png)

---

## 2. Custom RAG Knowledge Base & Lead-Capture Website Chatbot
📂 **Folder:** [`02-custom-rag-ai-chatbot`](./02-custom-rag-ai-chatbot)

- **Problem Solved:** Service businesses lose high-intent website visitors after hours and cannot risk generic AI bots hallucinating prices or policies.
- **What It Does:**
  - Multi-tenant web chat widget with instant preset switching (**Apex Dental Studio** & **Skyline Realty**) plus live **`.txt` / `.pdf` FAQ upload**.
  - Retrieval-Augmented Generation (RAG) answers strictly from verified business documentation with **source citations**.
  - Built-in **conversational lead capture** collects Name, Email/Phone, and Preferred Time on pricing/booking intent and logs every lead into a live **Captured Leads Admin Dashboard** with CSV export.

![Custom RAG Chatbot with Citations](./media/02-rag-chatbot/01_apex_dental_rag_citations.png)

---

## 3. Automated Inbound Lead Triage & CRM Sync System (n8n + Webhook App)
📂 **Folder:** [`03-n8n-workflow-automation-suite`](./03-n8n-workflow-automation-suite)

- **Problem Solved:** Slow inbound lead response and manual CRM data entry cause high-value B2B deals to go cold.
- **What It Does:**
  - Includes a complete, import-ready **[`n8n-lead-triage-workflow.json`](./03-n8n-workflow-automation-suite/n8n-lead-triage-workflow.json)** blueprint: *Webhook Trigger → AI Lead Qualifier Agent → High-Value vs. Standard Router → Google Sheets/CRM Append → Slack VIP Alert & Gmail Personalized Auto-Reply*.
  - Companion **FastAPI Client Inquiry Simulator** fires real JSON webhook payloads locally or to a live n8n instance and renders a node-by-node execution trace dashboard.

![n8n Inbound Lead Triage Dashboard](./media/03-n8n-automation/03_vip_and_standard_routing_dashboard.png)

---

## 4. Conversion-First B2B Landing Page + Lead Capture API
📂 **Folder:** [`04-conversion-landing-page`](./04-conversion-landing-page)

- **Problem Solved:** Service businesses pay for ad clicks, then lose the lead because the page has no clear next step.
- **What It Does:**
  - A full landing page with one job per section: hero promise, trust strip, priced pain, 3-step flow, testimonial, 3-tier pricing, FAQ and a single CTA.
  - Every CTA opens a real form. The FastAPI backend validates the entry, saves it to `data/demo_requests.json` and exports all requests to CSV.
  - Responsive from 1440 px down to 390 px, with a dark hero panel that previews the product.

![Conversion landing page hero](./media/04-conversion-landing-page/01_hero_and_queue.png)

![Pricing section](./media/04-conversion-landing-page/02_pricing_three_tiers.png)

---

## 5. Instagram Carousel Designer (1080 × 1350 PNG)
📂 **Folder:** [`05-instagram-carousel-designer`](./05-instagram-carousel-designer)

- **Problem Solved:** Agencies need 20+ branded carousel slides a month and cannot hand-build each one.
- **What It Does:**
  - Pick a content preset and a brand theme; the server renders a 6-slide carousel as 1080 × 1350 PNG files you can post as-is.
  - 5 layout types (`hook`, `point`, `stat`, `quote`, `cta`) and 3 themes (Midnight Signal, Warm Paper, Deep Forest).
  - Text wraps to the safe margin, and the footer carries the handle plus a progress dot for each slide. Download the full set as a zip.

![Carousel designer UI](./media/05-carousel-design/01_designer_ui_ai_agency_midnight.png)

![Rendered hook slide](./media/05-carousel-design/03_slide_hook_1080x1350.png)

---

## 6. Client Proposal & Executive PDF Designer
📂 **Folder:** [`06-proposal-pdf-designer`](./06-proposal-pdf-designer)

- **Problem Solved:** Freelancers lose deals by sending a plain-text quote two days late.
- **What It Does:**
  - Builds a branded A4 proposal in one click: full-bleed cover, executive summary with 4 metrics, scope table, delivery timeline, investment table, why-us, next steps and a signature block.
  - Renders every page to PNG with PyMuPDF for the in-app preview, and hands over a downloadable PDF.
  - Client names, scope, prices and dates all live in `proposal_data.py`.

![Proposal PDF designer](./media/06-proposal-pdf/01_designer_ui_pdf_preview.png)

![Proposal cover page](./media/06-proposal-pdf/02_cover_page.png)

---

## Quick Local Setup (Any Project)

Each project folder is fully self-contained with its own `requirements.txt`, `.env.example`, and `README.md`:

```bash
# Example: Run Project 1
cd 01-ai-lead-gen-outreach-engine
pip install -r requirements.txt
streamlit run app.py --server.port 8501

# Example: Run Project 2
cd 02-custom-rag-ai-chatbot
pip install -r requirements.txt
uvicorn main:app --host 127.0.0.1 --port 8502

# Example: Run Project 3
cd 03-n8n-workflow-automation-suite
pip install -r requirements.txt
uvicorn main:app --host 127.0.0.1 --port 8503

# Example: Run Project 4 (web design + lead capture)
cd 04-conversion-landing-page
pip install -r requirements.txt
uvicorn main:app --host 127.0.0.1 --port 8504

# Example: Run Project 5 (carousel designer)
cd 05-instagram-carousel-designer
pip install -r requirements.txt
uvicorn main:app --host 127.0.0.1 --port 8505

# Example: Run Project 6 (proposal PDF designer)
cd 06-proposal-pdf-designer
pip install -r requirements.txt
uvicorn main:app --host 127.0.0.1 --port 8506
```

---

## Work With Me
Need a custom AI lead-generation engine, RAG knowledge chatbot, or n8n workflow automation built in **3–7 days** on your own accounts?
- **Skills:** AI Agent Development · Lead Generation · Chatbot Development · Workflow Automation · n8n · Python · API Integration · Web Design · Graphic Design · Social Media Design · Presentation & PDF Design
