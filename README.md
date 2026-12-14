# ⚡ AI Automation, Lead Generation & Custom Chatbot Portfolio

**By Ravi Tanti** — *AI Lead Gen & Custom Chatbot Systems Builder | Automated Outreach & Support Workflows*

A production-grade portfolio of 3 end-to-end AI systems built to save B2B teams **15+ hours/week**, turn manual outreach into predictable pipeline, and automate 24/7 customer support and inbound lead routing.

> **100% Client-Owned Architecture:** Every project runs cleanly out-of-the-box in **`DEMO_MODE=true`** (zero API quota required for evaluation) and toggles seamlessly to live **Google Gemini** or **OpenAI** APIs on your own keys.

---

## Portfolio Projects Overview

| # | Project | Business Use Case | Core Tech Stack | Folder |
| :-: | :--- | :--- | :--- | :--- |
| **01** | **AI B2B Lead Enrichment & Hyper-Personalized Cold Email Engine** | B2B Marketing Agencies & SaaS Outbound Sales | Python, Streamlit, Pandas, Gemini / OpenAI API | [`01-ai-lead-gen-outreach-engine`](./01-ai-lead-gen-outreach-engine) |
| **02** | **Custom RAG Knowledge Base & Lead-Capture Website Chatbot** | Luxury Real Estate & Dental Clinic 24/7 Support + Booking | Python, FastAPI, RAG (TF-IDF + `pypdf`), TailwindCSS, Gemini / OpenAI API | [`02-custom-rag-ai-chatbot`](./02-custom-rag-ai-chatbot) |
| **03** | **Automated Inbound Lead Triage & CRM Sync System** | Automated Inbound Qualification, Slack VIP Alerts, CRM & Gmail Sync | n8n Workflow JSON, Python, FastAPI, Webhooks, Google Sheets / Slack / Gmail | [`03-n8n-workflow-automation-suite`](./03-n8n-workflow-automation-suite) |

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
```

---

## Work With Me
Need a custom AI lead-generation engine, RAG knowledge chatbot, or n8n workflow automation built in **3–7 days** on your own accounts?
- **Skills:** AI Agent Development · Lead Generation · Chatbot Development · Workflow Automation · n8n · Python · API Integration
