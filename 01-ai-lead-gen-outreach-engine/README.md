# ⚡ AI B2B Lead Enrichment & Hyper-Personalized Cold Email Engine

A production-ready B2B outbound intelligence and copywriting dashboard built for **marketing agencies, SaaS sales teams, and RevOps leaders**. Upload any CSV of target accounts and run a multi-step AI agent pipeline that researches each company's niche and pain points, scores ICP fit (1–10), and generates ready-to-send cold emails, LinkedIn connection notes, and Day-4 follow-ups.

## Business Impact
- **Saves 15+ hours/week** of manual SDR prospect research and copywriting.
- **Prioritizes high-intent accounts** using structured 1–10 ICP fit scoring.
- **100% Client-Owned:** Runs on your own Gemini or OpenAI API keys with zero per-seat SaaS lock-in.

## Key Features
1. **CSV Upload + Built-In 10-Company B2B Sample Dataset** (`data/sample_leads.csv`).
2. **Multi-Step AI Agent Pipeline** (`agent_pipeline.py`):
   - **Step 1:** Niche classification & pain-point extraction from company signals.
   - **Step 2:** Structured ICP Fit Scoring (1–10) + tiering (`High-Intent`, `Medium-Fit`, `Low-Fit`).
   - **Step 3:** Multi-channel copy generation (Cold Email, ≤300-char LinkedIn Note, Day-4 Follow-Up).
3. **Demo Mock Mode (`DEMO_MODE=true`)**: Works out-of-the-box with realistic company-specific outputs and zero API quota usage. Toggle off to use live **Google Gemini (`gemini-2.5-flash`)** or **OpenAI (`gpt-4o-mini`)**.
4. **Live KPI Dashboard & One-Click CSV Export** ready for Instantly, Smartlead, Apollo, HubSpot, or Google Sheets.

## Quick Start

```bash
# 1. Copy environment template
cp .env.example .env

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch the Streamlit dashboard
streamlit run app.py --server.port 8501
```

Open **http://localhost:8501** in your browser.

## Switching to Live AI Mode
1. Edit `.env` and set `DEMO_MODE=false`.
2. Set `AI_PROVIDER=gemini` (with `GEMINI_API_KEY`) or `AI_PROVIDER=openai` (with `OPENAI_API_KEY`).
3. Restart Streamlit or toggle **Demo Mock Mode** off in the sidebar.
