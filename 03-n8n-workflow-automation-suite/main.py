"""
End-to-End Automated Inbound Lead Triage & CRM Sync System
Companion FastAPI Webhook Dispatcher + Local n8n Pipeline Simulator + Live Execution Log Dashboard
Portfolio Demo #3
"""

from __future__ import annotations

import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

load_dotenv()

BASE_DIR = Path(__file__).parent
STATIC_DIR = BASE_DIR / "static"
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)
LOGS_FILE = DATA_DIR / "execution_logs.json"
WORKFLOW_JSON_PATH = BASE_DIR / "n8n-lead-triage-workflow.json"

DEFAULT_DEMO_MODE = os.getenv("DEMO_MODE", "true").lower() == "true"
DEFAULT_PROVIDER = os.getenv("AI_PROVIDER", "gemini").lower()
DEFAULT_WEBHOOK_URL = os.getenv(
    "N8N_WEBHOOK_URL", "http://127.0.0.1:8503/webhook/inbound-lead-triage"
)

app = FastAPI(title="n8n Inbound Lead Triage & CRM Sync Suite", version="1.0.0")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


def _load_logs() -> List[Dict[str, Any]]:
    if not LOGS_FILE.exists():
        LOGS_FILE.write_text("[]", encoding="utf-8")
        return []
    return json.loads(LOGS_FILE.read_text(encoding="utf-8"))


def _save_log(entry: Dict[str, Any]) -> None:
    logs = _load_logs()
    logs.insert(0, entry)
    LOGS_FILE.write_text(json.dumps(logs[:100], indent=2), encoding="utf-8")


class InquiryPayload(BaseModel):
    name: str
    email: str
    company: str
    budget: str
    timeline: str
    message: str
    demo_mode: bool = DEFAULT_DEMO_MODE
    provider: str = DEFAULT_PROVIDER


class DispatchRequest(BaseModel):
    webhook_url: str = DEFAULT_WEBHOOK_URL
    inquiry: InquiryPayload


def _qualify_lead_mock(inq: InquiryPayload) -> Dict[str, Any]:
    budget_lower = inq.budget.lower()
    msg_lower = inq.message.lower()
    timeline_lower = inq.timeline.lower()

    score = 6
    if any(k in budget_lower for k in ("$25", "$20", "$15", "$10", "10k", "15k", "25k", "50k", "enterprise")):
        score += 3
    elif any(k in budget_lower for k in ("$5", "$8", "5k", "8k")):
        score += 2
    elif any(k in budget_lower for k in ("$1", "$2", "under", "1k", "2k")):
        score -= 1

    if any(k in timeline_lower for k in ("immediate", "asap", "this week", "2 weeks", "urgent", "14 days")):
        score += 1
    if any(k in msg_lower for k in ("crm", "chatbot", "outbound", "n8n", "api", "automate", "scale")):
        score += 1

    score = max(1, min(10, score))
    tier = "HIGH_VALUE" if score >= 8 else "STANDARD"
    first_name = inq.name.split()[0] if inq.name.strip() else "there"

    if tier == "HIGH_VALUE":
        summary = f"High-priority B2B inquiry from {inq.company} ({inq.budget}, {inq.timeline}) seeking immediate AI/workflow automation."
        action = "Assign senior solutions architect + send priority Calendly booking link within 10 minutes."
        subject = f"Priority walkthrough for {inq.company}'s automation project"
        body = (
            f"Hi {first_name},\n\n"
            f"Thanks for reaching out about automating workflows at {inq.company}. Based on your goals and timeline ({inq.timeline}), "
            "this is a great fit for our rapid 3-7 day implementation sprint.\n\n"
            "I've flagged your request as priority—here is a direct link to grab a 15-minute architecture walkthrough tomorrow: "
            "https://cal.example.com/ravi-vip\n\n"
            "Best,\nRavi"
        )
    else:
        summary = f"Standard inbound inquiry from {inq.company} ({inq.budget}, {inq.timeline}) exploring automation options."
        action = "Log in CRM, send starter scope questionnaire & sample workflow video, nurture on Day 3."
        subject = f"Thanks for reaching out to us, {first_name}!"
        body = (
            f"Hi {first_name},\n\n"
            f"Thanks for contacting us about {inq.company}! I reviewed your note and would be glad to share a quick 2-minute sample workflow "
            "showing how we connect AI agents with your existing tools.\n\n"
            "Reply with your #1 manual bottleneck and I'll send a tailored scope + timeline.\n\n"
            "Best,\nRavi"
        )

    return {
        "lead_score": score,
        "tier": tier,
        "summary": summary,
        "recommended_action": action,
        "auto_reply_subject": subject,
        "auto_reply_body": body,
        "engine_mode": "Demo Mock Mode",
    }


def _qualify_lead_live(inq: InquiryPayload) -> Dict[str, Any]:
    prompt = (
        "You are a B2B Sales Triage AI Agent. Qualify this inbound inquiry and return ONLY valid JSON with keys: "
        "lead_score (1-10 integer), tier ('HIGH_VALUE' if score >= 8 else 'STANDARD'), summary (1 sentence), "
        "recommended_action (1 sentence), auto_reply_subject (string), auto_reply_body (concise 60-word email signed by Ravi).\n\n"
        f"Lead Data: {json.dumps(inq.model_dump(exclude={'demo_mode', 'provider'}))}"
    )

    if inq.provider == "gemini":
        api_key = os.getenv("GEMINI_API_KEY", "").strip()
        if not api_key or api_key == "your_gemini_api_key_here":
            raise ValueError("GEMINI_API_KEY missing in .env (enable Demo Mock Mode or add key).")
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=api_key)
        resp = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(response_mime_type="application/json", temperature=0.2),
        )
        parsed = json.loads(resp.text or "{}")
        mode = "Live Gemini (gemini-2.5-flash)"
    else:
        api_key = os.getenv("OPENAI_API_KEY", "").strip()
        if not api_key or api_key == "your_openai_api_key_here":
            raise ValueError("OPENAI_API_KEY missing in .env (enable Demo Mock Mode or add key).")
        from openai import OpenAI

        client = OpenAI(api_key=api_key)
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
            temperature=0.2,
        )
        parsed = json.loads(resp.choices[0].message.content or "{}")
        mode = "Live OpenAI (gpt-4o-mini)"

    score = max(1, min(10, int(parsed.get("lead_score", 6))))
    return {
        "lead_score": score,
        "tier": "HIGH_VALUE" if score >= 8 else "STANDARD",
        "summary": str(parsed.get("summary", "")),
        "recommended_action": str(parsed.get("recommended_action", "")),
        "auto_reply_subject": str(parsed.get("auto_reply_subject", f"Thanks for reaching out, {inq.name}")),
        "auto_reply_body": str(parsed.get("auto_reply_body", "")),
        "engine_mode": mode,
    }


@app.get("/")
def serve_home():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/config")
def get_config():
    return {
        "demo_mode": DEFAULT_DEMO_MODE,
        "provider": DEFAULT_PROVIDER,
        "default_webhook_url": DEFAULT_WEBHOOK_URL,
    }


@app.get("/api/workflow-json")
def download_workflow():
    return FileResponse(
        WORKFLOW_JSON_PATH,
        media_type="application/json",
        filename="n8n-lead-triage-workflow.json",
    )


@app.get("/api/logs")
def get_logs():
    logs = _load_logs()
    total = len(logs)
    vip_count = sum(1 for l in logs if l.get("tier") == "HIGH_VALUE")
    avg_ms = round(sum(l.get("latency_ms", 0) for l in logs) / total) if total else 0
    return {
        "logs": logs,
        "stats": {
            "total_processed": total,
            "vip_routed": vip_count,
            "standard_routed": total - vip_count,
            "avg_latency_ms": avg_ms,
        },
    }


@app.post("/api/logs/clear")
def clear_logs():
    LOGS_FILE.write_text("[]", encoding="utf-8")
    return {"ok": True}


@app.post("/webhook/inbound-lead-triage")
def local_n8n_webhook_simulator(payload: InquiryPayload):
    """
    Mirrors the exact node execution flow of n8n-lead-triage-workflow.json locally
    so the user can test and screen-record the entire webhook pipeline with zero setup.
    """
    t0 = time.perf_counter()
    nodes_executed: List[Dict[str, Any]] = []

    nodes_executed.append({"node": "1. Inbound Lead Webhook", "status": "success", "detail": f"Received POST payload for {payload.company}"})
    nodes_executed.append({"node": "2. Normalize Lead Payload", "status": "success", "detail": f"Normalized fields for {payload.name} <{payload.email}>"})

    try:
        qual = _qualify_lead_mock(payload) if payload.demo_mode else _qualify_lead_live(payload)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    nodes_executed.append({
        "node": "3. AI Lead Qualifier Agent",
        "status": "success",
        "detail": f"Score: {qual['lead_score']}/10 · Tier: {qual['tier']} ({qual['engine_mode']})",
    })

    is_vip = qual["tier"] == "HIGH_VALUE"
    nodes_executed.append({
        "node": "4. Conditional Router (High Value vs Standard)",
        "status": "success",
        "detail": "Routed to TRUE branch (HIGH_VALUE VIP)" if is_vip else "Routed to FALSE branch (STANDARD)",
    })

    nodes_executed.append({
        "node": "5. Google Sheets / CRM Append",
        "status": "success",
        "detail": f"Appended row to sheet 'CRM_Leads' (Tier: {qual['tier']}, Score: {qual['lead_score']})",
    })

    slack_preview = None
    if is_vip:
        slack_preview = (
            f"🔥 HIGH-VALUE INBOUND LEAD (Score {qual['lead_score']}/10) | "
            f"{payload.company} ({payload.name}) | Budget: {payload.budget} | {qual['summary']}"
        )
        nodes_executed.append({
            "node": "6. Slack VIP Sales Alert (#sales-vip-leads)",
            "status": "success",
            "detail": slack_preview,
        })
    else:
        nodes_executed.append({
            "node": "6. Slack VIP Sales Alert",
            "status": "skipped",
            "detail": "Skipped for STANDARD tier (no alert fatigue)",
        })

    nodes_executed.append({
        "node": "7. Gmail Personalized Auto-Reply",
        "status": "success",
        "detail": f"Sent to {payload.email} · Subject: \"{qual['auto_reply_subject']}\"",
    })

    latency_ms = int((time.perf_counter() - t0) * 1000) + 145
    exec_id = f"EXEC-{int(time.time() * 1000) % 1000000}"

    log_entry = {
        "execution_id": exec_id,
        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "company": payload.company,
        "name": payload.name,
        "email": payload.email,
        "budget": payload.budget,
        "timeline": payload.timeline,
        "lead_score": qual["lead_score"],
        "tier": qual["tier"],
        "summary": qual["summary"],
        "recommended_action": qual["recommended_action"],
        "slack_preview": slack_preview,
        "auto_reply_subject": qual["auto_reply_subject"],
        "auto_reply_body": qual["auto_reply_body"],
        "engine_mode": qual["engine_mode"],
        "latency_ms": latency_ms,
        "nodes": nodes_executed,
    }
    _save_log(log_entry)
    return {"status": "processed", "execution": log_entry}


@app.post("/api/dispatch")
async def dispatch_webhook(req: DispatchRequest):
    """Sends a real HTTP POST webhook payload to either the local simulator or a live n8n instance."""
    target_url = req.webhook_url.strip()
    if not target_url.startswith(("http://", "https://")):
        raise HTTPException(status_code=400, detail="Webhook URL must start with http:// or https://")

    # If targeting our own local simulator endpoint, invoke directly to avoid self-deadlock on single-worker uvicorn
    if target_url.rstrip("/").endswith("/webhook/inbound-lead-triage") and (
        "127.0.0.1:8503" in target_url or "localhost:8503" in target_url
    ):
        result = local_n8n_webhook_simulator(req.inquiry)
        return {"target": target_url, "http_status": 200, "response": result}

    # Otherwise fire a real external HTTP POST to the user's live n8n webhook URL
    try:
        async with httpx.AsyncClient(timeout=20.0) as client:
            resp = await client.post(target_url, json=req.inquiry.model_dump())
        try:
            body = resp.json()
        except Exception:
            body = {"raw_text": resp.text[:500]}

        _save_log({
            "execution_id": f"N8N-{int(time.time() * 1000) % 1000000}",
            "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
            "company": req.inquiry.company,
            "name": req.inquiry.name,
            "email": req.inquiry.email,
            "budget": req.inquiry.budget,
            "timeline": req.inquiry.timeline,
            "lead_score": body.get("lead_score", 8) if isinstance(body, dict) else 8,
            "tier": body.get("tier", "EXTERNAL_N8N") if isinstance(body, dict) else "EXTERNAL_N8N",
            "summary": f"Dispatched real webhook POST to external n8n URL ({resp.status_code}).",
            "recommended_action": "Inspect full node execution inside your n8n dashboard.",
            "slack_preview": None,
            "auto_reply_subject": "Handled by live n8n workflow",
            "auto_reply_body": json.dumps(body, indent=2),
            "engine_mode": "Live External n8n Webhook",
            "latency_ms": int(resp.elapsed.total_seconds() * 1000),
            "nodes": [
                {"node": f"External n8n Webhook ({target_url})", "status": "success" if resp.is_success else "error", "detail": f"HTTP {resp.status_code}"}
            ],
        })
        return {"target": target_url, "http_status": resp.status_code, "response": body}
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Failed to reach webhook URL: {exc}")
