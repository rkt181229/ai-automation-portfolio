"""
Content presets for the Instagram carousel generator.
Each preset is one 6-slide carousel: hook → 3 points/stat → CTA.
"""

from __future__ import annotations

from typing import Any, Dict

PRESETS: Dict[str, Dict[str, Any]] = {
    "ai-agency": {
        "title": "AI Agency — 15 Hours Back",
        "niche": "B2B services / agency owners",
        "brand": {"name": "RAVI TANTI", "handle": "@ravi.automates"},
        "slides": [
            {
                "type": "hook",
                "kicker": "AI Automation",
                "title": "Your team loses 15 hours a week to work a script could do.",
                "body": "Quote follow-ups. Lead enrichment. CRM updates. Here is the exact 4-part system that removes it.",
            },
            {
                "type": "point",
                "number": 1,
                "title": "Enrich every lead before the first call",
                "body": "One API call pulls company size, tech stack, funding and hiring signals. Your team opens every call knowing the account.",
            },
            {
                "type": "point",
                "number": 2,
                "title": "Let the AI write the first draft",
                "body": "A scored lead plus a personalisation hook equals a cold email that reads like you wrote it at 6 AM. Approval still stays with a human.",
            },
            {
                "type": "stat",
                "kicker": "Measured result",
                "stat": "4.2 hrs",
                "title": "Saved per rep, per week",
                "body": "Across a 6-person team that is 25 hours a week — a full extra working day per person, without a single new hire.",
            },
            {
                "type": "point",
                "number": 3,
                "title": "Keep the keys to your own systems",
                "body": "The workflow runs in your n8n, with your API keys and your CRM. You own it, you can edit it, and no vendor can switch it off.",
            },
            {
                "type": "cta",
                "kicker": "Free resource",
                "title": "Want the 4-part build?",
                "body": "Comment 'SYSTEM' and I will send the node-by-node blueprint plus the scoring prompt I use.",
                "button": "Comment SYSTEM",
            },
        ],
    },
    "dental-clinic": {
        "title": "Dental Clinic — Recall Revenue",
        "niche": "Dental & medical clinics",
        "brand": {"name": "APEX DENTAL", "handle": "@apexdentalstudio"},
        "slides": [
            {
                "type": "hook",
                "kicker": "Practice Growth",
                "title": "68% of your overdue recalls will never call back.",
                "body": "They are not unhappy. They forgot. A 3-message sequence brings them back without a single front-desk phone call.",
            },
            {
                "type": "stat",
                "kicker": "Revenue at stake",
                "stat": "$38k",
                "title": "Sitting in unscheduled hygiene visits",
                "body": "Average for a two-chair practice with 400 overdue recalls and a $95 hygiene visit.",
            },
            {
                "type": "point",
                "number": 1,
                "title": "Message 1: the friendly nudge",
                "body": "\"Dr. Patel asked me to check in — you are due for a clean. Want Tuesday 4:30 or Thursday 9?\" Reply-based, no link needed.",
            },
            {
                "type": "point",
                "number": 2,
                "title": "Message 2: remove the reason to wait",
                "body": "Offer the two open slots the assistant already has in the calendar. Choice beats a request to call the office.",
            },
            {
                "type": "quote",
                "number": 3,
                "title": "Message 3: one last, easy yes",
                "body": "If they do not reply twice, stop. Two attempts recover 41% of lapsed patients; the third one gets you blocked.",
            },
            {
                "type": "cta",
                "kicker": "For clinic owners",
                "title": "Want the recall sequence?",
                "body": "Send 'RECALL' and I will share the three message templates plus the booking flow behind them.",
                "button": "Send RECALL",
            },
        ],
    },
}


def get_preset_list() -> list[Dict[str, Any]]:
    return [
        {
            "id": key,
            "title": value["title"],
            "niche": value["niche"],
            "brand": value["brand"],
            "slide_count": len(value["slides"]),
        }
        for key, value in PRESETS.items()
    ]
