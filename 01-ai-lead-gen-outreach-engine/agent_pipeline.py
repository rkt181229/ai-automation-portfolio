"""
Multi-Step AI Lead Enrichment & Hyper-Personalized Outreach Pipeline.

Supports:
  - Demo Mock Mode (DEMO_MODE=true): Deterministic, ultra-realistic B2B intelligence
    and copywriting with zero API calls or quota limits.
  - Live AI Mode (DEMO_MODE=false): Gemini (google-genai) or OpenAI (openai) structured
    JSON outputs with graceful error handling.
"""

from __future__ import annotations

import hashlib
import json
import os
import time
from dataclasses import asdict, dataclass
from typing import Any, Callable, Dict, Optional

from dotenv import load_dotenv

load_dotenv()


@dataclass
class EnrichedLead:
    company_name: str
    website: str
    industry: str
    employee_count: str
    contact_name: str
    contact_title: str
    contact_email: str
    recent_signal: str
    niche_summary: str
    key_pain_points: str
    icp_score: int
    icp_tier: str
    icp_reasoning: str
    personalization_hook: str
    cold_email_subject: str
    cold_email_body: str
    linkedin_note: str
    followup_subject: str
    followup_body: str
    engine_mode: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


# Pre-crafted realistic B2B intelligence for the 10 sample leads so Demo Mode
# demonstrates authentic Principal-level prompt engineering output.
_SAMPLE_ENRICHMENTS: Dict[str, Dict[str, Any]] = {
    "CloudScale Analytics": {
        "niche_summary": "Mid-market B2B SaaS providing real-time cloud data analytics for product and RevOps teams.",
        "key_pain_points": "1) Ramping 6 newly hired SDRs without sacrificing personalization quality. 2) High research overhead per prospect slowing pipeline velocity post-Series A.",
        "icp_score": 9,
        "icp_reasoning": "Fresh Series A funding ($12M), active SDR hiring, and direct VP of Growth buyer with immediate pipeline targets.",
        "personalization_hook": "Congrats on the $12M Series A and scaling the SDR org—ramping 6 reps cleanly usually creates a research bottleneck before quota hits.",
        "cold_email_subject": "Ramping CloudScale's 6 new SDRs without generic outreach",
        "cold_email_body": (
            "Hi Maya,\n\n"
            "Congrats on CloudScale Analytics' $12M Series A and expanding the SDR team.\n\n"
            "When SaaS teams add 5+ reps at once, the biggest hidden drag is manual prospect research—reps either spend 2+ hours/day researching accounts or default to generic templates that tank reply rates.\n\n"
            "We build custom AI lead-enrichment and outreach engines that pull account signals, score ICP fit automatically, and draft tailored first-touch emails straight into your CRM—saving each rep ~12 hours/week.\n\n"
            "Open to a quick 2-minute Loom walkthrough showing how this would look on 20 of CloudScale's target accounts?\n\n"
            "Best,\nRavi"
        ),
        "linkedin_note": "Hi Maya—congrats on CloudScale's Series A! Saw you're hiring 6 SDRs. I build custom AI lead-enrichment & personalized outreach pipelines for B2B SaaS teams. Would love to connect.",
        "followup_subject": "Re: Ramping CloudScale's 6 new SDRs without generic outreach",
        "followup_body": (
            "Hi Maya,\n\n"
            "Quick bump on this—I mocked up a 3-step enrichment workflow tailored for data analytics buyers (triggering off hiring + tech stack signals).\n\n"
            "Happy to send the 2-minute walkthrough video over—no call needed unless it looks useful.\n\n"
            "Best,\nRavi"
        ),
    },
    "FinPulse Payments": {
        "niche_summary": "B2B FinTech payment infrastructure platform moving upmarket with a new enterprise API tier.",
        "key_pain_points": "1) Translating technical API capabilities into CFO/RevOps-ready outbound messaging. 2) Identifying mid-market/enterprise merchants actively migrating payment stacks.",
        "icp_score": 9,
        "icp_reasoning": "New enterprise API launch creates urgent outbound demand; Head of RevOps owns GTM automation stack.",
        "personalization_hook": "Saw FinPulse just rolled out the new enterprise API tier—building targeted outbound for technical FinTech buyers is notoriously manual.",
        "cold_email_subject": "Automating enterprise pipeline for FinPulse's new API tier",
        "cold_email_body": (
            "Hi Daniel,\n\n"
            "Saw FinPulse just launched its new enterprise API tier—huge milestone for moving upmarket.\n\n"
            "Most RevOps teams we speak with hit a wall when launching an enterprise tier: reps need deep account context (payment stack, compliance needs, growth signals) to convert CFOs and CTOs, which doesn't scale manually.\n\n"
            "I build custom AI enrichment + hyper-personalized outreach workflows that run on your own API keys and sync directly to HubSpot/Salesforce.\n\n"
            "Worth sharing a 2-minute sample workflow built for enterprise FinTech prospecting?\n\n"
            "Best,\nRavi"
        ),
        "linkedin_note": "Hi Daniel—noticed FinPulse's new enterprise API tier launch. I help RevOps leaders automate AI lead research & outbound personalization. Would love to connect here!",
        "followup_subject": "Re: Automating enterprise pipeline for FinPulse's new API tier",
        "followup_body": (
            "Hi Daniel,\n\n"
            "Floating this back up—if your team is already running outbound for the enterprise API tier, I can run 15 sample target accounts through our AI scorer + email generator so you can judge the quality firsthand.\n\n"
            "Want me to send that over?\n\n"
            "Best,\nRavi"
        ),
    },
    "Apex Growth Agency": {
        "niche_summary": "Boutique B2B performance marketing agency scaling SaaS retainers.",
        "key_pain_points": "1) Delivering consistent outbound lead flow across 12+ new SaaS retainers without adding headcount. 2) Maintaining high personalization at agency scale.",
        "icp_score": 10,
        "icp_reasoning": "Exact ideal buyer: agency founder actively scaling SaaS retainers who needs repeatable, white-labelable AI outbound systems.",
        "personalization_hook": "Expanding into 12 new SaaS retainers is awesome—usually that's the exact inflection point where manual prospecting breaks agency margins.",
        "cold_email_subject": "Protecting margins across Apex Growth's 12 new SaaS retainers",
        "cold_email_body": (
            "Hi Elena,\n\n"
            "Congrats on Apex Growth's expansion into the SaaS vertical—12 new retainers is serious momentum.\n\n"
            "At that client volume, manual lead research and campaign copywriting usually start eating into agency margins fast. I build turnkey AI lead-enrichment and outreach pipelines (Python + n8n + LLM APIs) that agencies own 100% on their own accounts—cutting campaign prep time by 15+ hours/week.\n\n"
            "Would it be helpful if I sent a quick 2-minute demo of how agencies run multi-client personalization automatically?\n\n"
            "Best,\nRavi"
        ),
        "linkedin_note": "Hi Elena—congrats on expanding Apex Growth into SaaS! I build custom AI lead-gen & outreach automation systems that agencies own 100%. Would love to connect.",
        "followup_subject": "Re: Protecting margins across Apex Growth's 12 new SaaS retainers",
        "followup_body": (
            "Hi Elena,\n\n"
            "Quick follow-up—most agency founders I work with replace 2–3 disconnected SaaS tools with one owned AI enrichment + outreach workflow in under a week.\n\n"
            "Happy to share a 2-minute screen recording if outbound efficiency is on your Q2 radar.\n\n"
            "Best,\nRavi"
        ),
    },
    "MedSync HealthTech": {
        "niche_summary": "Healthcare SaaS providing multi-clinic patient scheduling and intake automation.",
        "key_pain_points": "1) Onboarding and supporting 40 clinics creates heavy operational and customer-support inquiry volume. 2) Reaching clinic administrators with tailored compliance-safe outbound.",
        "icp_score": 8,
        "icp_reasoning": "Strong operational scaling signal (40-clinic rollout); COO cares deeply about workflow automation and support efficiency.",
        "personalization_hook": "Rolling out scheduling across 40 clinics is a massive operational lift—both for onboarding support and expanding to the next cohort of clinic groups.",
        "cold_email_subject": "Cutting operational bottlenecks during MedSync's 40-clinic rollout",
        "cold_email_body": (
            "Hi Dr. Patel,\n\n"
            "Impressive to see MedSync rolling out its multi-clinic scheduling platform across 40 clinics.\n\n"
            "During multi-site rollouts, two things usually strain ops teams: repetitive clinic onboarding questions and manually prospecting the next wave of multi-location healthcare groups.\n\n"
            "I build custom AI knowledge chatbots and automated lead-qualification workflows that connect directly to your existing CRM and docs—typically saving ops teams 15+ hours/week.\n\n"
            "Open to a brief 2-minute walkthrough of a healthcare-ready workflow?\n\n"
            "Best,\nRavi"
        ),
        "linkedin_note": "Hi Dr. Patel—saw MedSync's 40-clinic rollout! I build custom AI automation & knowledge-base support systems for Healthcare SaaS teams. Would love to connect.",
        "followup_subject": "Re: Cutting operational bottlenecks during MedSync's 40-clinic rollout",
        "followup_body": (
            "Hi Dr. Patel,\n\n"
            "Just circling back—happy to share a short video showing how a custom RAG assistant handles clinic FAQ & booking triage automatically with zero hallucinations.\n\n"
            "Best,\nRavi"
        ),
    },
    "FreightFlow Logistics": {
        "niche_summary": "Tech-enabled supply chain & freight logistics provider expanding regional hubs.",
        "key_pain_points": "1) Scaling outbound to regional shippers across 2 new hubs with lean sales ops. 2) Slow lead response and manual CRM data entry across territories.",
        "icp_score": 8,
        "icp_reasoning": "210-person company opening 2 new regional hubs and scaling outbound sales—strong fit for automated lead gen + CRM sync.",
        "personalization_hook": "Opening 2 new regional hubs while scaling outbound sales means your reps need territory-specific shipper lists fast.",
        "cold_email_subject": "Faster territory prospecting for FreightFlow's 2 new hubs",
        "cold_email_body": (
            "Hi Marcus,\n\n"
            "Congrats on FreightFlow opening 2 new regional hubs and expanding the outbound sales team.\n\n"
            "Filling pipeline for new territories usually stalls on manual account research and CRM hygiene. We build automated AI lead-enrichment and outreach pipelines that identify high-fit regional shippers, draft tailored emails, and log everything straight to your CRM.\n\n"
            "Would you be open to seeing a 2-minute walkthrough tailored to logistics outbound?\n\n"
            "Best,\nRavi"
        ),
        "linkedin_note": "Hi Marcus—congrats on FreightFlow's 2 new regional hubs! I build AI outbound & CRM automation pipelines for scaling B2B sales teams. Let's connect.",
        "followup_subject": "Re: Faster territory prospecting for FreightFlow's 2 new hubs",
        "followup_body": (
            "Hi Marcus,\n\n"
            "Quick note in case this got buried—we can deploy a full lead-enrichment + personalized outreach workflow on your own accounts in 5 days.\n\n"
            "Happy to send a quick sample output for 10 regional shippers if useful.\n\n"
            "Best,\nRavi"
        ),
    },
    "CyberShield Ops": {
        "niche_summary": "Mid-market cybersecurity SaaS focused on SOC2 compliance automation.",
        "key_pain_points": "1) Turning benchmark report downloads into qualified sales conversations quickly. 2) Standing out in crowded security buyer inboxes.",
        "icp_score": 9,
        "icp_reasoning": "Demand Gen leader actively publishing lead magnets (SOC2 report) who needs automated lead enrichment & rapid follow-up.",
        "personalization_hook": "Loved seeing the new SOC2 benchmark report—converting content downloads into booked demos usually breaks down in the follow-up gap.",
        "cold_email_subject": "Turning CyberShield's SOC2 report downloads into booked demos",
        "cold_email_body": (
            "Hi Sophia,\n\n"
            "Saw CyberShield Ops just published the SOC2 compliance benchmark report for mid-market teams—great demand-gen asset.\n\n"
            "Most security teams lose 40%+ of content-driven leads because follow-up is either generic or takes hours. I build AI inbound triage + personalized outreach engines that enrich every lead instantly, score ICP fit, and send tailored follow-ups within 60 seconds.\n\n"
            "Mind if I send a 2-minute walkthrough of how this integrates with your existing CRM?\n\n"
            "Best,\nRavi"
        ),
        "linkedin_note": "Hi Sophia—great SOC2 benchmark report from CyberShield Ops! I build AI lead enrichment & automated follow-up workflows for B2B SaaS demand gen teams. Let's connect!",
        "followup_subject": "Re: Turning CyberShield's SOC2 report downloads into booked demos",
        "followup_body": (
            "Hi Sophia,\n\n"
            "Bumping this briefly—if speed-to-lead on your report downloads is a focus this quarter, I'd love to share a quick 2-minute demo of our n8n + AI qualification pipeline.\n\n"
            "Best,\nRavi"
        ),
    },
    "PropTech Nexus": {
        "niche_summary": "Commercial real estate technology platform partnering with national brokerage networks.",
        "key_pain_points": "1) Educating and capturing inquiries from hundreds of individual commercial brokers across 3 new partner networks. 2) Manual partner outreach tracking.",
        "icp_score": 8,
        "icp_reasoning": "New brokerage network partnerships create immediate B2B2B outreach and 24/7 partner support automation needs.",
        "personalization_hook": "Partnering with 3 national brokerage networks is a huge distribution unlock—activating individual brokers is usually the next bottleneck.",
        "cold_email_subject": "Activating brokers across PropTech Nexus's 3 new networks",
        "cold_email_body": (
            "Hi Liam,\n\n"
            "Congrats on PropTech Nexus partnering with 3 national commercial brokerage networks.\n\n"
            "Turning network-level partnerships into active broker adoption usually requires personalized outreach and instant Q&A support—which quickly overwhelms lean BD teams. I build custom AI outreach engines and 24/7 knowledge chatbots that qualify leads and sync directly to your CRM.\n\n"
            "Open to a 2-minute walkthrough showing how real estate tech teams automate broker activation?\n\n"
            "Best,\nRavi"
        ),
        "linkedin_note": "Hi Liam—congrats on the 3 national brokerage partnerships at PropTech Nexus! I build AI outreach & custom chatbot systems for PropTech teams. Would love to connect.",
        "followup_subject": "Re: Activating brokers across PropTech Nexus's 3 new networks",
        "followup_body": (
            "Hi Liam,\n\n"
            "Quick follow-up—happy to send over a 2-minute screen recording of a PropTech lead-capture chatbot + automated outreach workflow we built.\n\n"
            "Best,\nRavi"
        ),
    },
    "TalentBridge AI": {
        "niche_summary": "AI-powered enterprise recruiting and talent matching SaaS.",
        "key_pain_points": "1) Handling 2x enterprise demo requests without slowing down qualification or letting high-value leads slip. 2) Automating pre-call research for AEs.",
        "icp_score": 9,
        "icp_reasoning": "Doubling enterprise demo volume creates acute inbound triage pain; Co-Founder can make fast buying decisions.",
        "personalization_hook": "Doubling enterprise demo requests in Q3 is a great problem to have—triaging and routing them cleanly before AEs get buried is the tricky part.",
        "cold_email_subject": "Handling TalentBridge's 2x enterprise demo volume automatically",
        "cold_email_body": (
            "Hi Priya,\n\n"
            "Congrats on doubling enterprise demo requests at TalentBridge AI in Q3!\n\n"
            "When inbound volume spikes that fast, AEs often spend hours manually qualifying leads and researching accounts before calls. I build automated inbound triage + AI lead-enrichment pipelines (n8n + Python + CRM sync) that qualify every inquiry in seconds, alert Slack for high-value enterprise leads, and trigger personalized follow-ups.\n\n"
            "Would a quick 2-minute walkthrough of this architecture be useful?\n\n"
            "Best,\nRavi"
        ),
        "linkedin_note": "Hi Priya—congrats on doubling enterprise demos at TalentBridge AI! I build AI inbound triage & CRM workflow automations for fast-growing SaaS teams. Let's connect.",
        "followup_subject": "Re: Handling TalentBridge's 2x enterprise demo volume automatically",
        "followup_body": (
            "Hi Priya,\n\n"
            "Floating this up—we typically get a full AI inbound triage + Slack/CRM routing workflow live in 3–5 days on your own accounts.\n\n"
            "Happy to share a quick demo video if helpful.\n\n"
            "Best,\nRavi"
        ),
    },
    "DevForge Cloud": {
        "niche_summary": "Developer tools and DevOps cloud platform transitioning from PLG to hybrid enterprise outbound.",
        "key_pain_points": "1) Converting self-serve developer signups into enterprise pipeline with relevant, non-salesy outreach. 2) Identifying high-intent teams using product/hiring signals.",
        "icp_score": 7,
        "icp_reasoning": "Transitioning from PLG to enterprise outbound is a strong trigger, though DevTools buyers require extra technical precision.",
        "personalization_hook": "Moving from pure PLG to hybrid enterprise outbound is tough because developer buyers ignore generic sales emails immediately.",
        "cold_email_subject": "Signal-based outbound for DevForge's PLG-to-enterprise shift",
        "cold_email_body": (
            "Hi Alexei,\n\n"
            "Noticed DevForge Cloud is layering an enterprise outbound motion on top of your PLG growth.\n\n"
            "DevOps leaders delete generic cold emails on sight—the only outbound that converts references real technical context. I build custom AI enrichment pipelines that analyze company engineering signals, score enterprise readiness, and draft crisp, technical outreach straight into your CRM.\n\n"
            "Open to a 2-minute walkthrough of how this works?\n\n"
            "Best,\nRavi"
        ),
        "linkedin_note": "Hi Alexei—saw DevForge's move toward hybrid enterprise outbound. I build AI signal-enrichment & personalized outreach systems for SaaS marketing teams. Let's connect!",
        "followup_subject": "Re: Signal-based outbound for DevForge's PLG-to-enterprise shift",
        "followup_body": (
            "Hi Alexei,\n\n"
            "Quick bump—happy to run 10 of your target engineering orgs through a sample enrichment pipeline so you can see the technical depth of the output.\n\n"
            "Best,\nRavi"
        ),
    },
    "GreenGrid Energy": {
        "niche_summary": "Commercial solar and clean-energy infrastructure provider targeting warehouse operators.",
        "key_pain_points": "1) Researching 200+ commercial warehouse operators (facility footprint, ownership, energy incentives) manually. 2) Multi-touch follow-up over longer B2B sales cycles.",
        "icp_score": 6,
        "icp_reasoning": "Clear target list of 200+ accounts, though traditional commercial energy sales cycles move slower than SaaS.",
        "personalization_hook": "Targeting 200+ commercial warehouse operators in 2026 requires tailored ROI hooks per facility rather than one-size-fits-all outreach.",
        "cold_email_subject": "Automating outreach to 200+ commercial warehouse operators",
        "cold_email_body": (
            "Hi Hannah,\n\n"
            "Saw GreenGrid Energy is targeting 200+ commercial warehouse operators this year.\n\n"
            "Researching each operator's facility profile and writing tailored energy-savings outreach manually takes weeks of sales time. I build custom AI lead-enrichment and email automation systems that research prospects, prioritize top-fit accounts, and sync personalized sequences straight to Google Sheets or your CRM.\n\n"
            "Would you like to see a 2-minute demo of how we automate B2B account research?\n\n"
            "Best,\nRavi"
        ),
        "linkedin_note": "Hi Hannah—saw GreenGrid's push into commercial warehouse solar. I build AI lead-enrichment & automated B2B outreach systems. Would love to connect!",
        "followup_subject": "Re: Automating outreach to 200+ commercial warehouse operators",
        "followup_body": (
            "Hi Hannah,\n\n"
            "Quick follow-up—if your commercial team wants to save 15+ hours/week on prospect research and follow-ups, I'd be happy to send a short walkthrough video.\n\n"
            "Best,\nRavi"
        ),
    },
}


def _score_to_tier(score: int) -> str:
    if score >= 8:
        return "High-Intent"
    if score >= 6:
        return "Medium-Fit"
    return "Low-Fit"


def _dynamic_mock_enrich(lead: Dict[str, Any], offer_summary: str) -> EnrichedLead:
    """Generates tailored enrichment for any custom CSV row in Demo Mode."""
    company = str(lead.get("company_name", "Target Company")).strip()
    website = str(lead.get("website", "")).strip()
    industry = str(lead.get("industry", "B2B Services")).strip()
    emp = str(lead.get("employee_count", "50")).strip()
    contact = str(lead.get("contact_name", "there")).strip()
    first_name = contact.split()[0] if contact else "there"
    title = str(lead.get("contact_title", "Decision Maker")).strip()
    email = str(lead.get("contact_email", "")).strip()
    signal = str(lead.get("recent_signal", "Scaling B2B operations and outbound pipeline")).strip()

    if company in _SAMPLE_ENRICHMENTS:
        preset = _SAMPLE_ENRICHMENTS[company]
        score = int(preset["icp_score"])
        return EnrichedLead(
            company_name=company,
            website=website,
            industry=industry,
            employee_count=emp,
            contact_name=contact,
            contact_title=title,
            contact_email=email,
            recent_signal=signal,
            niche_summary=preset["niche_summary"],
            key_pain_points=preset["key_pain_points"],
            icp_score=score,
            icp_tier=_score_to_tier(score),
            icp_reasoning=preset["icp_reasoning"],
            personalization_hook=preset["personalization_hook"],
            cold_email_subject=preset["cold_email_subject"],
            cold_email_body=preset["cold_email_body"],
            linkedin_note=preset["linkedin_note"],
            followup_subject=preset["followup_subject"],
            followup_body=preset["followup_body"],
            engine_mode="Demo Mock Mode",
        )

    # Deterministic score (6-9) for uploaded custom leads
    digest = int(hashlib.md5(company.encode("utf-8")).hexdigest()[:4], 16)
    score = 6 + (digest % 4)
    return EnrichedLead(
        company_name=company,
        website=website,
        industry=industry,
        employee_count=emp,
        contact_name=contact,
        contact_title=title,
        contact_email=email,
        recent_signal=signal,
        niche_summary=f"{industry} organization (~{emp} employees) focused on scaling revenue and operational efficiency.",
        key_pain_points=(
            f"1) Manual prospect research and outreach personalization slowing down {title} goals. "
            f"2) Disconnected CRM/workflow handoffs creating follow-up leakage."
        ),
        icp_score=score,
        icp_tier=_score_to_tier(score),
        icp_reasoning=f"Strong alignment with {industry} profile, active growth signal ('{signal}'), and senior buyer ({title}).",
        personalization_hook=f"Noticed {company}'s recent momentum ({signal})—scaling outbound cleanly at this stage usually creates manual research bottlenecks.",
        cold_email_subject=f"Quick idea for {company}'s outbound & workflow automation",
        cold_email_body=(
            f"Hi {first_name},\n\n"
            f"Saw the recent update at {company} ({signal})—impressive momentum in {industry}.\n\n"
            f"Teams at your stage (~{emp} people) often hit a bottleneck where manual lead research and follow-ups eat up 15+ hours a week. "
            f"We help teams like yours with: {offer_summary}.\n\n"
            f"Open to a quick 2-minute walkthrough tailored to {company}?\n\n"
            f"Best,\nRavi"
        ),
        linkedin_note=f"Hi {first_name}—saw {company}'s update ({signal[:65]}). I build custom AI lead-gen & workflow automation systems for {industry} teams. Would love to connect!",
        followup_subject=f"Re: Quick idea for {company}'s outbound & workflow automation",
        followup_body=(
            f"Hi {first_name},\n\n"
            f"Quick bump on my note—happy to share a 2-minute sample workflow showing how we automate account research and personalized outreach for {industry} teams.\n\n"
            f"Best,\nRavi"
        ),
        engine_mode="Demo Mock Mode",
    )


def _build_llm_prompt(lead: Dict[str, Any], offer_summary: str, target_icp: str) -> str:
    return f"""You are a Principal B2B Outbound Strategist and AI Sales Copywriter.
Analyze the following B2B lead and produce strictly valid JSON matching the schema below.

MY OFFER: {offer_summary}
MY IDEAL CUSTOMER PROFILE (ICP): {target_icp}

LEAD DATA:
- Company: {lead.get('company_name', '')}
- Website: {lead.get('website', '')}
- Industry: {lead.get('industry', '')}
- Employee Count: {lead.get('employee_count', '')}
- Contact Name: {lead.get('contact_name', '')}
- Contact Title: {lead.get('contact_title', '')}
- Recent Signal: {lead.get('recent_signal', '')}

Return ONLY a JSON object with these exact keys:
{{
  "niche_summary": "1-sentence description of the company's niche",
  "key_pain_points": "2 specific numbered pain points tied to their industry and signal",
  "icp_score": 8,
  "icp_reasoning": "1-sentence justification for the 1-10 ICP score",
  "personalization_hook": "1 crisp opening hook referencing their recent signal",
  "cold_email_subject": "Under 9 words, natural, no spammy buzzwords",
  "cold_email_body": "Concise 80-110 word hyper-personalized cold email signed by Ravi",
  "linkedin_note": "Under 260 characters, warm and non-salesy",
  "followup_subject": "Re: <cold_email_subject>",
  "followup_body": "Short 45-65 word Day-4 value-add follow-up signed by Ravi"
}}"""


def _live_ai_enrich(
    lead: Dict[str, Any],
    offer_summary: str,
    target_icp: str,
    provider: str = "gemini",
) -> EnrichedLead:
    prompt = _build_llm_prompt(lead, offer_summary, target_icp)
    raw_text = ""

    if provider == "gemini":
        api_key = os.getenv("GEMINI_API_KEY", "").strip()
        if not api_key or api_key == "your_gemini_api_key_here":
            raise ValueError("GEMINI_API_KEY is missing. Set it in .env or enable Demo Mock Mode.")
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.4,
            ),
        )
        raw_text = response.text or "{}"
        mode_label = "Live Gemini (gemini-2.5-flash)"
    else:
        api_key = os.getenv("OPENAI_API_KEY", "").strip()
        if not api_key or api_key == "your_openai_api_key_here":
            raise ValueError("OPENAI_API_KEY is missing. Set it in .env or enable Demo Mock Mode.")
        from openai import OpenAI

        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
            temperature=0.4,
        )
        raw_text = response.choices[0].message.content or "{}"
        mode_label = "Live OpenAI (gpt-4o-mini)"

    parsed = json.loads(raw_text)
    score = max(1, min(10, int(parsed.get("icp_score", 7))))

    return EnrichedLead(
        company_name=str(lead.get("company_name", "")),
        website=str(lead.get("website", "")),
        industry=str(lead.get("industry", "")),
        employee_count=str(lead.get("employee_count", "")),
        contact_name=str(lead.get("contact_name", "")),
        contact_title=str(lead.get("contact_title", "")),
        contact_email=str(lead.get("contact_email", "")),
        recent_signal=str(lead.get("recent_signal", "")),
        niche_summary=str(parsed.get("niche_summary", "")),
        key_pain_points=str(parsed.get("key_pain_points", "")),
        icp_score=score,
        icp_tier=_score_to_tier(score),
        icp_reasoning=str(parsed.get("icp_reasoning", "")),
        personalization_hook=str(parsed.get("personalization_hook", "")),
        cold_email_subject=str(parsed.get("cold_email_subject", "")),
        cold_email_body=str(parsed.get("cold_email_body", "")),
        linkedin_note=str(parsed.get("linkedin_note", "")),
        followup_subject=str(parsed.get("followup_subject", "")),
        followup_body=str(parsed.get("followup_body", "")),
        engine_mode=mode_label,
    )


def enrich_lead_pipeline(
    lead: Dict[str, Any],
    offer_summary: str,
    target_icp: str,
    demo_mode: bool = True,
    provider: str = "gemini",
    on_step: Optional[Callable[[str], None]] = None,
) -> EnrichedLead:
    """Runs the 3-stage enrichment & copywriting agent pipeline for a single lead."""
    company = lead.get("company_name", "Lead")
    if on_step:
        on_step(f"Agent 1/3 · Researching niche & pain points for {company}...")
    if demo_mode:
        time.sleep(0.08)
        if on_step:
            on_step(f"Agent 2/3 · Calculating ICP fit score for {company}...")
        time.sleep(0.06)
        if on_step:
            on_step(f"Agent 3/3 · Drafting cold email, LinkedIn note & follow-up for {company}...")
        time.sleep(0.06)
        return _dynamic_mock_enrich(lead, offer_summary)

    if on_step:
        on_step(f"Live AI ({provider}) · Enriching & writing copy for {company}...")
    return _live_ai_enrich(lead, offer_summary, target_icp, provider=provider)
