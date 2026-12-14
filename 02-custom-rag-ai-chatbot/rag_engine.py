"""
Lightweight, zero-bloat RAG Engine + Conversational Lead Capture Engine.

Features:
  - Pure-Python TF-IDF cosine similarity retrieval with strict source citations.
  - Supports .txt and .pdf custom FAQ uploads (chunked cleanly with source labels).
  - Supports Demo Mock Mode (DEMO_MODE=true) and Live Gemini / OpenAI APIs.
  - Stateful conversational lead capture triggered naturally on booking/pricing intent.
"""

from __future__ import annotations

import math
import os
import re
from collections import Counter
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

from dotenv import load_dotenv

load_dotenv()

STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being", "to", "of",
    "and", "or", "in", "on", "at", "for", "with", "about", "as", "by", "from", "that",
    "this", "it", "you", "your", "we", "our", "i", "me", "my", "do", "does", "can",
    "could", "would", "should", "what", "how", "when", "where", "which", "who", "have",
    "has", "had", "there", "their", "they", "them", "will", "just", "any", "all",
}

LEAD_INTENT_KEYWORDS = (
    "book", "booking", "schedule", "appointment", "viewing", "tour", "consultation",
    "consult", "price", "pricing", "cost", "quote", "fee", "fees", "how much",
    "reserve", "slot", "visit", "call me", "contact me", "interested in",
)

EMAIL_REGEX = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
PHONE_REGEX = re.compile(r"(?:\+?\d[\d\s\-().]{7,}\d)")
TIME_HINTS = (
    "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday",
    "tomorrow", "today", "next week", "this week", "morning", "afternoon", "evening",
    "am", "pm", "at ", "o'clock",
)


@dataclass
class KBChunk:
    chunk_id: str
    source: str
    content: str


def _tokenize(text: str) -> List[str]:
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [w for w in words if len(w) > 1 and w not in STOPWORDS]


def chunk_text(text: str, source_name: str, chunk_size: int = 550) -> List[KBChunk]:
    """Splits uploaded text into clean overlapping-free paragraph chunks."""
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n+", text) if p.strip()]
    chunks: List[KBChunk] = []
    buffer = ""
    idx = 1

    for para in paragraphs:
        if len(buffer) + len(para) + 1 <= chunk_size:
            buffer = f"{buffer}\n{para}".strip()
        else:
            if buffer:
                chunks.append(KBChunk(chunk_id=f"{source_name}#{idx}", source=source_name, content=buffer))
                idx += 1
            buffer = para
    if buffer:
        chunks.append(KBChunk(chunk_id=f"{source_name}#{idx}", source=source_name, content=buffer))

    return chunks


class RAGEngine:
    def __init__(self, documents: List[Dict[str, str]]):
        self.chunks: List[KBChunk] = []
        for i, doc in enumerate(documents):
            self.chunks.append(
                KBChunk(
                    chunk_id=f"doc-{i+1}",
                    source=doc["source"],
                    content=doc["content"],
                )
            )

    def add_document_text(self, source_name: str, raw_text: str) -> int:
        new_chunks = chunk_text(raw_text, source_name)
        self.chunks.extend(new_chunks)
        return len(new_chunks)

    def retrieve(self, query: str, top_k: int = 3) -> List[Tuple[KBChunk, float]]:
        q_tokens = _tokenize(query)
        if not q_tokens or not self.chunks:
            return []

        doc_tokens = [_tokenize(f"{c.source} {c.content}") for c in self.chunks]
        n_docs = len(doc_tokens)

        # Compute IDF
        df: Counter = Counter()
        for tokens in doc_tokens:
            for t in set(tokens):
                df[t] += 1

        idf = {t: math.log((n_docs + 1) / (freq + 1)) + 1.0 for t, freq in df.items()}

        def tfidf_vec(tokens: List[str]) -> Dict[str, float]:
            tf = Counter(tokens)
            total = max(len(tokens), 1)
            return {t: (cnt / total) * idf.get(t, 1.0) for t, cnt in tf.items()}

        q_vec = tfidf_vec(q_tokens)
        q_norm = math.sqrt(sum(v * v for v in q_vec.values())) or 1.0

        scored: List[Tuple[KBChunk, float]] = []
        for chunk, tokens in zip(self.chunks, doc_tokens):
            d_vec = tfidf_vec(tokens)
            d_norm = math.sqrt(sum(v * v for v in d_vec.values())) or 1.0
            dot = sum(q_vec.get(t, 0.0) * d_vec.get(t, 0.0) for t in q_vec)
            score = dot / (q_norm * d_norm)
            if score > 0.04:
                scored.append((chunk, round(score, 3)))

        scored.sort(key=lambda item: item[1], reverse=True)
        return scored[:top_k]

    def generate_answer(
        self,
        business_name: str,
        query: str,
        retrieved: List[Tuple[KBChunk, float]],
        demo_mode: bool = True,
        provider: str = "gemini",
    ) -> Tuple[str, List[Dict[str, Any]], str]:
        if not retrieved:
            return (
                f"I couldn't find that specific detail in {business_name}'s knowledge base. "
                "I strictly answer from our verified business documentation so I never guess. "
                "Would you like me to connect you with our team or book a quick consultation?",
                [],
                "Demo Mock Mode" if demo_mode else f"Live {provider.upper()}",
            )

        citations = [
            {
                "source": chunk.source,
                "score": score,
                "excerpt": chunk.content[:180] + ("..." if len(chunk.content) > 180 else ""),
            }
            for chunk, score in retrieved
        ]

        if demo_mode:
            # Grounded extractive synthesis from top retrieved chunks
            top_chunk = retrieved[0][0]
            sentences = re.split(r"(?<=[.!?])\s+", top_chunk.content.strip())
            q_terms = set(_tokenize(query))

            ranked_sentences = sorted(
                sentences,
                key=lambda s: len(q_terms.intersection(set(_tokenize(s)))),
                reverse=True,
            )
            selected = ranked_sentences[:3] if len(ranked_sentences) > 3 else sentences
            # Preserve natural reading order
            ordered = [s for s in sentences if s in selected]
            answer = " ".join(ordered)

            if len(retrieved) > 1 and retrieved[1][1] >= 0.14:
                second_first = re.split(r"(?<=[.!?])\s+", retrieved[1][0].content.strip())[0]
                answer = f"{answer}\n\nAdditionally: {second_first}"

            return answer, citations, "Demo Mock Mode"

        # Live Gemini or OpenAI grounded RAG call
        context_block = "\n\n".join(
            f"[Source: {c.source}]\n{c.content}" for c, _ in retrieved
        )
        system_prompt = (
            f"You are the official AI concierge for {business_name}. "
            "Answer the customer's question STRICTLY using the provided context below. "
            "Never invent prices, policies, or listings. Keep answers concise, warm, and helpful (2-4 sentences). "
            "If the context does not contain the answer, say so clearly."
        )
        user_prompt = f"CONTEXT:\n{context_block}\n\nCUSTOMER QUESTION:\n{query}"

        if provider == "gemini":
            api_key = os.getenv("GEMINI_API_KEY", "").strip()
            if not api_key or api_key == "your_gemini_api_key_here":
                raise ValueError("GEMINI_API_KEY missing in .env (enable Demo Mock Mode or add key).")
            from google import genai
            from google.genai import types

            client = genai.Client(api_key=api_key)
            resp = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=user_prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    temperature=0.2,
                ),
            )
            return (resp.text or "").strip(), citations, "Live Gemini (gemini-2.5-flash)"

        api_key = os.getenv("OPENAI_API_KEY", "").strip()
        if not api_key or api_key == "your_openai_api_key_here":
            raise ValueError("OPENAI_API_KEY missing in .env (enable Demo Mock Mode or add key).")
        from openai import OpenAI

        client = OpenAI(api_key=api_key)
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.2,
        )
        return (resp.choices[0].message.content or "").strip(), citations, "Live OpenAI (gpt-4o-mini)"


def detect_lead_intent(message: str) -> bool:
    lowered = message.lower()
    return any(kw in lowered for kw in LEAD_INTENT_KEYWORDS)


def extract_lead_fields(message: str, state: Dict[str, Optional[str]]) -> Dict[str, Optional[str]]:
    """Extracts name, email/phone, and preferred time from natural user replies."""
    updated = dict(state)
    text = message.strip()

    # 1. Contact (Email or Phone)
    if not updated.get("contact"):
        email_m = EMAIL_REGEX.search(text)
        phone_m = PHONE_REGEX.search(text)
        if email_m:
            updated["contact"] = email_m.group(0)
        elif phone_m:
            updated["contact"] = phone_m.group(0).strip()

    # 2. Preferred time
    if not updated.get("preferred_time"):
        lowered = text.lower()
        if any(hint in lowered for hint in TIME_HINTS):
            # If user is currently answering the preferred_time prompt, take the whole phrase cleanly
            cleaned = EMAIL_REGEX.sub("", text)
            cleaned = PHONE_REGEX.sub("", cleaned).strip(" ,.-")
            if cleaned:
                updated["preferred_time"] = cleaned[:100]

    # 3. Name extraction
    if not updated.get("name"):
        name_match = re.search(
            r"(?:my name is|i'm|i am|this is|call me)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)",
            text,
            flags=re.IGNORECASE,
        )
        if name_match:
            updated["name"] = name_match.group(1).strip().title()
        elif updated.get("awaiting") == "name":
            # User directly replied with their name
            candidate = EMAIL_REGEX.sub("", text)
            candidate = PHONE_REGEX.sub("", candidate).strip(" ,.-")
            words = [w for w in candidate.split() if w.isalpha()]
            if 1 <= len(words) <= 4:
                updated["name"] = " ".join(words).title()

    return updated


def next_lead_prompt(state: Dict[str, Optional[str]], business_name: str) -> Tuple[Optional[str], Optional[str]]:
    """Returns (next_field_name, natural_followup_question) or (None, None) when complete."""
    if not state.get("name"):
        return (
            "name",
            f"I'd love to get that scheduled for you with {business_name}! May I have your **full name**?",
        )
    if not state.get("contact"):
        return (
            "contact",
            f"Thanks, {state['name']}! What's the best **email address or phone number** to send your confirmation?",
        )
    if not state.get("preferred_time"):
        return (
            "preferred_time",
            "Got it! Lastly, what **day and time window** works best for you (e.g., *Thursday afternoon* or *Friday at 2 PM*)?",
        )
    return None, None
