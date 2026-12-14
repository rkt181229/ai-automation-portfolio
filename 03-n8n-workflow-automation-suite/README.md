# ⚙️ Automated Inbound Lead Triage & CRM Sync System (n8n + Webhook App)

An end-to-end **inbound lead qualification, routing, CRM sync, Slack alerting, and personalized Gmail auto-reply system** built with **n8n + Python FastAPI**. Includes a ready-to-import `n8n-lead-triage-workflow.json` blueprint and a companion local **Client Inquiry Simulator & Live Execution Log Dashboard**.

## System Architecture (Saves 15+ Hours/Week)

```mermaid
flowchart LR
    A["Website Form / Webhook Trigger\n(POST /webhook/inbound-lead-triage)"] --> B["Normalize Lead Payload\n(Name, Email, Company, Budget)"]
    B --> C["AI Lead Qualifier Agent\n(Gemini / OpenAI JSON Scoring 1-10)"]
    C --> D{"Conditional Router\nHigh-Value (Score >= 8)?"}
    D -- "YES · High-Value VIP" --> E["Google Sheets / CRM Append\n(Tagged HIGH_VALUE)"]
    E --> F["Slack VIP Alert\n(#sales-vip-leads)"]
    F --> G["Gmail Priority Auto-Reply\n(Direct VIP Booking Link)"]
    D -- "NO · Standard Fit" --> H["Google Sheets / CRM Append\n(Tagged STANDARD)"]
    H --> I["Gmail Helpful Auto-Reply\n(Sample Workflow + Scope Qs)"]
    G --> J["Webhook JSON Response\n& Execution Audit Log"]
    I --> J
```

### Why This Saves 15+ Hours/Week
| Manual Task Replaced | Manual Time / Lead | Automated Time | Weekly Savings (50 Leads/wk) |
| :--- | :--- | :--- | :--- |
| Reading & qualifying inbound forms | 6 min | 0.5 sec | ~5.0 hrs |
| Logging & tagging leads in CRM / Sheets | 4 min | 0.2 sec | ~3.3 hrs |
| Alerting sales reps in Slack for VIP deals | 3 min | 0.2 sec | ~2.5 hrs |
| Writing tailored first-touch email replies | 7 min | 0.5 sec | ~5.8 hrs |
| **Total** | **20 min / lead** | **< 2 sec** | **~16.6 hrs / week** |

## Included Files
- `n8n-lead-triage-workflow.json` — Ready-to-import n8n workflow file (Import directly via **n8n → Workflows → Import from File**).
- `main.py` + `static/index.html` — Companion **Client Inquiry Simulator** that fires real webhook payloads to either the built-in local pipeline simulator or a live n8n instance and renders a live node-by-node execution log dashboard.

## Quick Start

```bash
# 1. Copy environment template
cp .env.example .env

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch the Simulator & Execution Dashboard
uvicorn main:app --host 127.0.0.1 --port 8503
```

Open **http://localhost:8503** in your browser.

## Importing into a Live n8n Instance
1. Open your n8n instance (`https://app.n8n.cloud` or local `http://localhost:5678`).
2. Click **Add Workflow → Import from File** and select `n8n-lead-triage-workflow.json`.
3. Connect your **Google Sheets**, **Slack**, and **Gmail** credentials, and set `GEMINI_API_KEY` in n8n environment variables.
4. Activate the workflow, copy its **Production Webhook URL**, and paste it into the simulator UI to send live test leads!
