# 💬 Custom RAG Knowledge Base & Lead-Capture Website Chatbot

A multi-tenant, embeddable-style **Retrieval-Augmented Generation (RAG) website chatbot** built for **service businesses, luxury real estate brokerages, and medical/dental clinics**. It answers customer questions strictly from verified business documentation with **source citations**, and automatically captures qualified booking leads into an admin dashboard.

## Business Impact
- **24/7 Instant Customer Support** grounded strictly in your PDFs, FAQs, and pricing guides (zero hallucinated prices).
- **Automated Appointment Lead Capture:** Naturally collects Name, Email/Phone, and Preferred Time whenever a visitor asks about pricing or booking.
- **Multi-Tenant Architecture:** Switch between business presets (**Apex Dental Studio** & **Skyline Realty**) or upload custom `.txt`/`.pdf` FAQs live.

## Key Features
1. **Multi-Tenant Business Switcher:** Instant switching between *Apex Dental Studio* and *Skyline Realty* knowledge bases.
2. **Live `.txt` / `.pdf` Knowledge Upload:** Drag-and-drop custom FAQs parsed via `pypdf` and indexed into the RAG engine on the fly.
3. **Grounded RAG + Source Citations:** Pure-Python TF-IDF retrieval displays exact document sources under every answer.
4. **Conversational Lead Capture + Admin Dashboard:** Captures leads conversationally, persists them in `data/captured_leads.json`, and supports one-click CSV export.
5. **Demo Mock Mode (`DEMO_MODE=true`)** out-of-the-box, plus live **Gemini (`gemini-2.5-flash`)** and **OpenAI (`gpt-4o-mini`)** support.

## Quick Start

```bash
# 1. Copy environment template
cp .env.example .env

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch the FastAPI server
uvicorn main:app --host 127.0.0.1 --port 8502
```

Open **http://localhost:8502** in your browser.
