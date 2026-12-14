"""
Custom RAG Knowledge Base & Lead-Capture Website Chatbot (FastAPI Backend)
Portfolio Demo #2
"""

from __future__ import annotations

import csv
import io
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from pypdf import PdfReader

from knowledge_presets import PRESET_TENANTS, get_preset_list
from rag_engine import (
    RAGEngine,
    detect_lead_intent,
    extract_lead_fields,
    next_lead_prompt,
)

load_dotenv()

BASE_DIR = Path(__file__).parent
STATIC_DIR = BASE_DIR / "static"
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)
LEADS_FILE = DATA_DIR / "captured_leads.json"

DEFAULT_DEMO_MODE = os.getenv("DEMO_MODE", "true").lower() == "true"
DEFAULT_PROVIDER = os.getenv("AI_PROVIDER", "gemini").lower()

app = FastAPI(title="Custom RAG Knowledge Base & Lead-Capture Chatbot", version="1.0.0")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

# In-memory tenant RAG engines & session lead-capture state
TENANT_ENGINES: Dict[str, RAGEngine] = {
    tid: RAGEngine(data["documents"]) for tid, data in PRESET_TENANTS.items()
}
UPLOADED_DOCS: Dict[str, List[str]] = {tid: [] for tid in PRESET_TENANTS}
SESSION_STATE: Dict[str, Dict[str, Any]] = {}


def _load_leads() -> List[Dict[str, Any]]:
    if not LEADS_FILE.exists():
        # Seed with 2 realistic example leads so the Admin Tab looks rich immediately
        seed = [
            {
                "id": "LD-1001",
                "timestamp": "2026-12-14 09:15 UTC",
                "tenant_id": "apex_dental",
                "business": "Apex Dental Studio",
                "name": "Olivia Bennett",
                "contact": "olivia.bennett@example.com",
                "preferred_time": "Thursday at 2:30 PM",
                "inquiry_topic": "Porcelain Veneers & Smile Makeover Consultation",
                "status": "New Lead",
            },
            {
                "id": "LD-1002",
                "timestamp": "2026-12-14 09:42 UTC",
                "tenant_id": "skyline_realty",
                "business": "Skyline Realty",
                "name": "Carlos Mendez",
                "contact": "+1 (305) 555-0194",
                "preferred_time": "Saturday morning at 11:00 AM",
                "inquiry_topic": "Private Viewing — The Aurelia Penthouse ($4.85M)",
                "status": "VIP Qualified",
            },
        ]
        LEADS_FILE.write_text(json.dumps(seed, indent=2), encoding="utf-8")
        return seed
    return json.loads(LEADS_FILE.read_text(encoding="utf-8"))


def _save_lead(record: Dict[str, Any]) -> Dict[str, Any]:
    leads = _load_leads()
    record["id"] = f"LD-{1001 + len(leads)}"
    leads.insert(0, record)
    LEADS_FILE.write_text(json.dumps(leads, indent=2), encoding="utf-8")
    return record


class ChatRequest(BaseModel):
    session_id: str
    tenant_id: str
    message: str
    demo_mode: bool = DEFAULT_DEMO_MODE
    provider: str = DEFAULT_PROVIDER


class ResetRequest(BaseModel):
    session_id: str


@app.get("/")
def serve_home():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/config")
def get_config():
    tenants = get_preset_list()
    for t in tenants:
        tid = t["id"]
        t["chunk_count"] = len(TENANT_ENGINES[tid].chunks)
        t["uploaded_files"] = UPLOADED_DOCS[tid]
    return {
        "demo_mode": DEFAULT_DEMO_MODE,
        "provider": DEFAULT_PROVIDER,
        "tenants": tenants,
        "leads_count": len(_load_leads()),
    }


@app.post("/api/session/reset")
def reset_session(req: ResetRequest):
    SESSION_STATE.pop(req.session_id, None)
    return {"ok": True}


@app.post("/api/upload-kb")
async def upload_kb(
    tenant_id: str = Form(...),
    file: UploadFile = File(...),
):
    if tenant_id not in TENANT_ENGINES:
        raise HTTPException(status_code=404, detail="Unknown business preset.")

    filename = file.filename or "uploaded_faq.txt"
    ext = Path(filename).suffix.lower()
    raw_bytes = await file.read()

    if ext == ".txt" or ext == ".md":
        text = raw_bytes.decode("utf-8", errors="ignore")
    elif ext == ".pdf":
        reader = PdfReader(io.BytesIO(raw_bytes))
        pages = [page.extract_text() or "" for page in reader.pages]
        text = "\n\n".join(pages)
    else:
        raise HTTPException(status_code=400, detail="Only .txt, .md, and .pdf files are supported.")

    if not text.strip():
        raise HTTPException(status_code=400, detail="Could not extract readable text from the uploaded file.")

    added = TENANT_ENGINES[tenant_id].add_document_text(f"Uploaded: {filename}", text)
    if filename not in UPLOADED_DOCS[tenant_id]:
        UPLOADED_DOCS[tenant_id].append(filename)

    return {
        "ok": True,
        "filename": filename,
        "chunks_added": added,
        "total_chunks": len(TENANT_ENGINES[tenant_id].chunks),
        "uploaded_files": UPLOADED_DOCS[tenant_id],
    }


@app.post("/api/chat")
def chat(req: ChatRequest):
    if req.tenant_id not in TENANT_ENGINES:
        raise HTTPException(status_code=404, detail="Unknown business preset.")

    tenant = PRESET_TENANTS[req.tenant_id]
    engine = TENANT_ENGINES[req.tenant_id]
    user_msg = req.message.strip()
    if not user_msg:
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    state = SESSION_STATE.setdefault(
        req.session_id,
        {
            "capturing": False,
            "name": None,
            "contact": None,
            "preferred_time": None,
            "inquiry_topic": None,
            "awaiting": None,
        },
    )

    citations: List[Dict[str, Any]] = []
    lead_captured: Optional[Dict[str, Any]] = None
    engine_mode = "Demo Mock Mode" if req.demo_mode else f"Live {req.provider.upper()}"

    # If currently in conversational lead capture flow
    if state["capturing"]:
        updated = extract_lead_fields(user_msg, state)
        state.update(updated)
        next_field, prompt_text = next_lead_prompt(state, tenant["name"])
        state["awaiting"] = next_field

        if next_field is None:
            # All 3 fields collected — save lead!
            record = _save_lead(
                {
                    "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
                    "tenant_id": req.tenant_id,
                    "business": tenant["name"],
                    "name": state["name"],
                    "contact": state["contact"],
                    "preferred_time": state["preferred_time"],
                    "inquiry_topic": state["inquiry_topic"] or "Consultation / Booking Inquiry",
                    "status": "New Lead",
                }
            )
            lead_captured = record
            reply = (
                f"You're all set, **{record['name']}**! I've logged your request for **{tenant['name']}**:\n"
                f"• **Contact:** {record['contact']}\n"
                f"• **Preferred Time:** {record['preferred_time']}\n"
                f"• **Reference ID:** `{record['id']}`\n\n"
                "Our team has been notified and will confirm shortly. Is there anything else I can answer from our knowledge base?"
            )
            # Reset capture state for future messages
            SESSION_STATE[req.session_id] = {
                "capturing": False,
                "name": None,
                "contact": None,
                "preferred_time": None,
                "inquiry_topic": None,
                "awaiting": None,
            }
            return {
                "reply": reply,
                "citations": [],
                "lead_captured": lead_captured,
                "capturing_lead": False,
                "engine_mode": engine_mode,
            }

        return {
            "reply": prompt_text,
            "citations": [],
            "lead_captured": None,
            "capturing_lead": True,
            "engine_mode": engine_mode,
        }

    # Standard RAG retrieval + answer
    retrieved = engine.retrieve(user_msg, top_k=3)
    try:
        answer, citations, engine_mode = engine.generate_answer(
            business_name=tenant["name"],
            query=user_msg,
            retrieved=retrieved,
            demo_mode=req.demo_mode,
            provider=req.provider,
        )
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    # Naturally trigger conversational lead capture on pricing/booking intent
    if detect_lead_intent(user_msg):
        state["capturing"] = True
        state["inquiry_topic"] = user_msg[:90]
        state.update(extract_lead_fields(user_msg, state))
        next_field, prompt_text = next_lead_prompt(state, tenant["name"])
        state["awaiting"] = next_field
        if prompt_text:
            answer = f"{answer}\n\n{prompt_text}"

    return {
        "reply": answer,
        "citations": citations,
        "lead_captured": lead_captured,
        "capturing_lead": bool(state["capturing"]),
        "engine_mode": engine_mode,
    }


@app.get("/api/leads")
def list_leads():
    return {"leads": _load_leads()}


@app.get("/api/leads/export")
def export_leads():
    leads = _load_leads()
    output = io.StringIO()
    fields = ["id", "timestamp", "business", "name", "contact", "preferred_time", "inquiry_topic", "status"]
    writer = csv.DictWriter(output, fieldnames=fields)
    writer.writeheader()
    for row in leads:
        writer.writerow({k: row.get(k, "") for k in fields})
    output.seek(0)
    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=captured_chatbot_leads.csv"},
    )
