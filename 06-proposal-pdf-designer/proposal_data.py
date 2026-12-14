"""
Proposal content presets.
Each preset fills one branded A4 proposal deck.
"""

from __future__ import annotations

from typing import Any, Dict

BRAND = "Ravi Tanti · AI Automation & Design"
CONTACT = {
    "name": "Ravi Tanti",
    "role": "AI Automation & Chatbot Systems Builder",
    "email": "ravi@example.com",
    "site": "github.com/rkt181229/ai-automation-portfolio",
}

PROPOSALS: Dict[str, Dict[str, Any]] = {
    "lead-gen-engine": {
        "title": "AI Lead Enrichment & Cold Outreach Engine",
        "brand": BRAND,
        "client": {"company": "NorthGrid Facilities", "name": "Priya Raman", "role": "VP Revenue Operations"},
        "date": "14 December 2026",
        "valid_until": "28 December 2026",
        "currency": "$",
        "headline": "A 6-person team that reaches 4× more accounts — without hiring.",
        "summary": "Enrich, score and personalise every inbound and target account in under 60 seconds, then send from your own inbox.",
        "summary_paragraphs": [
            "NorthGrid receives 400+ inbound B2B demo requests per month. Today each request waits 11 hours before a rep reviews it, and 6 in 10 never get a tailored follow-up.",
            "This build puts a scoring agent and a copy agent in front of the human. Every lead arrives enriched with company size, stack, hiring signals and a personalisation hook, and a draft first email sits waiting for one click.",
            "You keep the keys: the workflow runs in your n8n instance with your API keys, your CRM and your mailbox. I hand over the code, the prompts and a 12-minute walkthrough video.",
        ],
        "metrics": [
            {"value": "4 days", "label": "Build and handover"},
            {"value": "< 60 s", "label": "Lead to enriched record"},
            {"value": "4×", "label": "Accounts reached per rep"},
            {"value": "100%", "label": "Client owns the system"},
        ],
        "scope": [
            {"deliverable": "Enrichment agent", "detail": "Python service that pulls firmographics, tech stack, funding and hiring signals, then writes a scored record.", "days": "1.0"},
            {"deliverable": "ICP scoring prompt", "detail": "Tuned 0–10 scoring rubric with reasoning and a written justification for every score.", "days": "0.5"},
            {"deliverable": "Copy agent", "detail": "Cold email, subject line, LinkedIn note and 2-step follow-up in your voice, with human approval gate.", "days": "1.0"},
            {"deliverable": "n8n workflow", "detail": "Importable workflow: webhook or CSV trigger, enrich, score, draft, CRM append, Slack digest.", "days": "1.0"},
            {"deliverable": "Docs + walkthrough", "detail": "Setup guide, prompt library, KPI dashboard and a recorded 12-minute handover.", "days": "0.5"},
        ],
        "scope_note": "Includes one revision round within 7 days of handover. Excludes ad spend, mailbox warm-up and CRM licences.",
        "timeline": [
            {"phase": "Day 1", "work": "Kickoff call, ICP questionnaire, access checklist, data sample review.", "outcome": "Approved scoring rubric"},
            {"phase": "Day 2", "work": "Enrichment agent and scoring prompt built and tested on 25 real accounts.", "outcome": "Scored sample you can check"},
            {"phase": "Day 3", "work": "Copy agent, approval gate and CRM mapping wired into n8n.", "outcome": "End-to-end run on live records"},
            {"phase": "Day 4", "work": "Docs, walkthrough recording, handover and credentials transfer.", "outcome": "You own the running system"},
        ],
        "investment": {
            "items": [
                {"name": "AI Lead Enrichment & Cold Outreach System", "amount": 2400},
            ],
            "total": 2400,
            "total_label": "Fixed price · 4-day delivery",
            "notes": "50% to start, 50% on handover. Card or bank transfer. Optional monthly tune-up: $300/mo, cancel anytime.",
        },
        "why_us": [
            "Shipped a working public demo of this exact engine — the GitHub repo and a recorded walkthrough are in the links below.",
            "You get your own API keys and your own n8n instance. No vendor lock-in and no per-seat fee.",
            "Fixed scope, fixed date, fixed price. If the build runs late, the price does not change.",
        ],
        "next_steps": [
            "Reply “Approved” to this proposal and I send the kickoff form the same day.",
            "I book a 20-minute access call to collect the API keys and CRM mapping.",
            "Build starts on your preferred Monday, handover lands 4 working days later.",
        ],
        "contact": CONTACT,
    },
    "rag-chatbot": {
        "title": "Custom RAG Website Chatbot & Knowledge Base",
        "brand": BRAND,
        "client": {"company": "Apex Dental Studio", "name": "Dr. Anika Patel", "role": "Clinic Owner"},
        "date": "14 December 2026",
        "valid_until": "28 December 2026",
        "currency": "$",
        "headline": "Answer every patient question at 11 PM — with the exact page cited.",
        "summary": "A website chatbot that answers only from your own documents, cites the source, and books the appointment.",
        "summary_paragraphs": [
            "Apex Dental Studio receives 140+ website chats a month. Two-thirds arrive after closing time, and the front desk answers the same six questions every morning: price, insurance, hours, parking, sedation and payment plans.",
            "This build puts a retrieval-augmented chatbot on your site. It reads your treatment list, pricing sheet, insurance note and FAQ, then answers with a citation under each reply — so it never invents a price or a policy.",
            "When a visitor asks about booking, it collects name, contact and a preferred time, then writes the lead to a dashboard your team can read and export.",
        ],
        "metrics": [
            {"value": "5 days", "label": "Build and handover"},
            {"value": "24/7", "label": "Coverage, no front-desk load"},
            {"value": "0", "label": "Invented prices (grounded only)"},
            {"value": "+38%", "label": "Typical after-hours booking lift"},
        ],
        "scope": [
            {"deliverable": "Knowledge base", "detail": "Your PDFs, pricing sheet and FAQ parsed, cleaned and indexed into a retrieval engine.", "days": "1.0"},
            {"deliverable": "Grounded answer engine", "detail": "Retrieval with source citations, a low-confidence hand-off and a no-guess fallback.", "days": "1.5"},
            {"deliverable": "Booking lead capture", "detail": "Conversational capture of name, contact and preferred time, with an admin dashboard and CSV export.", "days": "1.0"},
            {"deliverable": "Embeddable widget", "detail": "Branded chat widget, mobile responsive, one script tag for your site.", "days": "1.0"},
            {"deliverable": "Docs + walkthrough", "detail": "How to add documents, tune the tone, reset a session and read the leads.", "days": "0.5"},
        ],
        "scope_note": "Includes one revision round within 7 days. Excludes website redesign and paid AI usage above the agreed monthly cap.",
        "timeline": [
            {"phase": "Day 1", "work": "Kickoff, document collection, tone and compliance checklist.", "outcome": "Approved knowledge base"},
            {"phase": "Day 2", "work": "Retrieval engine and citation format built.", "outcome": "Test answers you can spot-check"},
            {"phase": "Day 3", "work": "Lead capture flow and admin dashboard.", "outcome": "Working booking conversation"},
            {"phase": "Day 4", "work": "Widget styling, mobile pass, embed on your staging site.", "outcome": "Live on staging"},
            {"phase": "Day 5", "work": "Walkthrough, handover, credentials transfer.", "outcome": "You own the system"},
        ],
        "investment": {
            "items": [
                {"name": "Custom RAG Website & Knowledge Base Chatbot", "amount": 2900},
                {"name": "Extra document set (second location)", "amount": 300},
            ],
            "total": 3200,
            "total_label": "Fixed price · 5-day delivery",
            "notes": "50% to start, 50% on handover. Optional monthly content update: $250/mo, cancel anytime.",
        },
        "why_us": [
            "A live multi-tenant demo is already public — switch between a dental and a real-estate knowledge base in one click.",
            "Answers cite the source document, so your team can verify every reply in seconds.",
            "Delivered in your own accounts, with documentation your staff can follow without me.",
        ],
        "next_steps": [
            "Reply “Approved” and I send the kickoff form plus a document checklist.",
            "You upload the treatment list, pricing sheet and insurance note.",
            "Build runs Monday to Friday, widget goes live on your staging site on day 5.",
        ],
        "contact": CONTACT,
    },
}


def get_proposal_list() -> list[Dict[str, Any]]:
    return [
        {
            "id": key,
            "title": value["title"],
            "client": value["client"]["company"],
            "total": value["investment"]["total"],
        }
        for key, value in PROPOSALS.items()
    ]
