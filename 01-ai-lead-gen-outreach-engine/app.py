"""
AI B2B Lead Enrichment & Hyper-Personalized Cold Email Engine
Streamlit Dashboard (Portfolio Demo #1)
"""

from __future__ import annotations

import os
from pathlib import Path

import pandas as pd
import streamlit as st
from dotenv import load_dotenv

from agent_pipeline import enrich_lead_pipeline

load_dotenv()

st.set_page_config(
    page_title="AI B2B Lead Enrichment & Outreach Engine",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom modern SaaS styling
st.markdown(
    """
    <style>
    .block-container { padding-top: 1.5rem; padding-bottom: 2rem; }
    .hero-banner {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 60%, #1d4ed8 100%);
        padding: 1.5rem 2rem;
        border-radius: 14px;
        color: #ffffff;
        margin-bottom: 1.25rem;
        border: 1px solid rgba(255,255,255,0.12);
    }
    .hero-banner h1 { margin: 0; font-size: 1.75rem; font-weight: 700; color: #ffffff; }
    .hero-banner p { margin: 0.4rem 0 0 0; color: #cbd5e1; font-size: 0.98rem; }
    .badge-high {
        background: #dcfce7; color: #166534; padding: 3px 10px;
        border-radius: 999px; font-weight: 600; font-size: 0.8rem;
    }
    .badge-med {
        background: #fef9c3; color: #854d0e; padding: 3px 10px;
        border-radius: 999px; font-weight: 600; font-size: 0.8rem;
    }
    .copy-box {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        color: #0f172a;
        white-space: pre-wrap;
        font-family: ui-sans-serif, system-ui, -apple-system, sans-serif;
        font-size: 0.93rem;
        line-height: 1.55;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

SAMPLE_CSV_PATH = Path(__file__).parent / "data" / "sample_leads.csv"
DEFAULT_DEMO_MODE = os.getenv("DEMO_MODE", "true").lower() == "true"
DEFAULT_PROVIDER = os.getenv("AI_PROVIDER", "gemini").lower()

# Initialize session state
if "raw_df" not in st.session_state:
    st.session_state.raw_df = pd.read_csv(SAMPLE_CSV_PATH)
if "enriched_df" not in st.session_state:
    st.session_state.enriched_df = None

# ── Sidebar Controls ──────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Engine Configuration")
    demo_mode = st.toggle(
        "Demo Mock Mode (Zero Quota)",
        value=DEFAULT_DEMO_MODE,
        help="Runs realistic built-in AI enrichment with no API key required. Turn off to call live Gemini or OpenAI APIs.",
    )
    provider = st.selectbox(
        "Live AI Provider",
        options=["gemini", "openai"],
        index=0 if DEFAULT_PROVIDER == "gemini" else 1,
        disabled=demo_mode,
    )

    st.divider()
    st.markdown("### 🎯 ICP & Offer Settings")
    offer_summary = st.text_area(
        "Your Core Offer",
        value="Custom AI lead-generation pipelines, website chatbots, and CRM workflow automations built in 3-7 days on your own accounts.",
        height=95,
    )
    target_icp = st.text_input(
        "Target ICP",
        value="B2B SaaS, FinTech & Agencies (25-250 employees) scaling outbound sales",
    )

    st.divider()
    st.markdown("### 📂 Lead List Source")
    uploaded_file = st.file_uploader("Upload Target Leads CSV", type=["csv"])
    if uploaded_file is not None:
        try:
            st.session_state.raw_df = pd.read_csv(uploaded_file)
            st.session_state.enriched_df = None
            st.success(f"Loaded {len(st.session_state.raw_df)} leads from CSV.")
        except Exception as exc:
            st.error(f"Could not read CSV: {exc}")

    if st.button("Load 10 B2B Sample Leads", use_container_width=True):
        st.session_state.raw_df = pd.read_csv(SAMPLE_CSV_PATH)
        st.session_state.enriched_df = None
        st.rerun()

# ── Header Banner ─────────────────────────────────────────────────────────────
mode_badge = "🟢 Demo Mock Mode Active" if demo_mode else f"🚀 Live AI Mode ({provider.upper()})"
st.markdown(
    f"""
    <div class="hero-banner">
        <h1>⚡ AI B2B Lead Enrichment & Hyper-Personalized Outreach Engine</h1>
        <p>Multi-step AI agent pipeline: Account Research → ICP Scoring (1–10) → Cold Email + LinkedIn + Follow-Up Copy · <strong>{mode_badge}</strong></p>
    </div>
    """,
    unsafe_allow_html=True,
)

raw_df: pd.DataFrame = st.session_state.raw_df
enriched_df: pd.DataFrame | None = st.session_state.enriched_df

# ── Live KPI Stats ────────────────────────────────────────────────────────────
total_leads = len(enriched_df) if enriched_df is not None else len(raw_df)
high_intent = int((enriched_df["icp_score"] >= 8).sum()) if enriched_df is not None else 0
avg_icp = round(float(enriched_df["icp_score"].mean()), 1) if enriched_df is not None else 0.0
hours_saved = round(total_leads * 0.45, 1)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Leads Loaded", f"{total_leads}")
c2.metric("High-Intent Leads (ICP ≥ 8)", f"{high_intent}" if enriched_df is not None else "Pending")
c3.metric("Average ICP Fit Score", f"{avg_icp} / 10" if enriched_df is not None else "Pending")
c4.metric("Est. Research Time Saved", f"{hours_saved} hrs")

st.markdown("")

# ── Input Preview & Run Action ────────────────────────────────────────────────
col_left, col_right = st.columns([3, 1])
with col_left:
    st.subheader("1. Target Leads Queue")
with col_right:
    run_clicked = st.button(
        "🚀 Run AI Enrichment Pipeline",
        type="primary",
        use_container_width=True,
    )

with st.expander("View Raw Input Leads Table", expanded=(enriched_df is None)):
    st.dataframe(raw_df, use_container_width=True, hide_index=True)

if run_clicked:
    progress_bar = st.progress(0)
    status_box = st.empty()
    results = []
    rows = raw_df.to_dict(orient="records")
    total = len(rows)

    try:
        for idx, row in enumerate(rows):
            enriched = enrich_lead_pipeline(
                lead=row,
                offer_summary=offer_summary,
                target_icp=target_icp,
                demo_mode=demo_mode,
                provider=provider,
                on_step=lambda msg: status_box.info(msg),
            )
            results.append(enriched.to_dict())
            progress_bar.progress((idx + 1) / max(total, 1))

        st.session_state.enriched_df = pd.DataFrame(results).sort_values(
            by="icp_score", ascending=False
        ).reset_index(drop=True)
        status_box.success(f"Completed multi-step enrichment & outreach generation for {total} B2B leads!")
        st.rerun()
    except Exception as exc:
        status_box.error(f"Pipeline error: {exc}")

# ── Enriched Results & Copy Inspector ─────────────────────────────────────────
if st.session_state.enriched_df is not None:
    edf: pd.DataFrame = st.session_state.enriched_df
    st.divider()

    top_l, top_r = st.columns([3, 1])
    with top_l:
        st.subheader("2. Enriched Leads & Generated Outreach Copy")
    with top_r:
        csv_bytes = edf.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Export Enriched CSV",
            data=csv_bytes,
            file_name="enriched_b2b_leads_outreach.csv",
            mime="text/csv",
            type="primary",
            use_container_width=True,
        )

    f1, f2 = st.columns([1, 2])
    with f1:
        min_score = st.slider("Filter by Minimum ICP Score", 1, 10, 1)
    with f2:
        tier_filter = st.multiselect(
            "Filter by Intent Tier",
            options=["High-Intent", "Medium-Fit", "Low-Fit"],
            default=["High-Intent", "Medium-Fit", "Low-Fit"],
        )

    filtered_df = edf[(edf["icp_score"] >= min_score) & (edf["icp_tier"].isin(tier_filter))]

    display_cols = [
        "company_name",
        "contact_name",
        "contact_title",
        "industry",
        "icp_score",
        "icp_tier",
        "personalization_hook",
        "cold_email_subject",
    ]
    st.dataframe(
        filtered_df[display_cols],
        use_container_width=True,
        hide_index=True,
        column_config={
            "company_name": "Company",
            "contact_name": "Contact",
            "contact_title": "Role",
            "industry": "Industry",
            "icp_score": st.column_config.ProgressColumn("ICP Score", min_value=1, max_value=10, format="%d / 10"),
            "icp_tier": "Tier",
            "personalization_hook": "Personalization Hook",
            "cold_email_subject": "Cold Email Subject",
        },
    )

    st.markdown("### 3. Lead Intelligence & Outreach Copy Inspector")
    if len(filtered_df) == 0:
        st.warning("No leads match the current filters.")
    else:
        selected_company = st.selectbox(
            "Select a company to inspect full AI research & outreach sequence:",
            options=filtered_df["company_name"].tolist(),
        )
        lead_row = filtered_df[filtered_df["company_name"] == selected_company].iloc[0]

        meta1, meta2 = st.columns([2, 1])
        with meta1:
            st.markdown(f"**{lead_row['company_name']}** · {lead_row['industry']} · {lead_row['website']}")
            st.caption(
                f"Contact: {lead_row['contact_name']} ({lead_row['contact_title']}) · {lead_row['contact_email']} · Signal: {lead_row['recent_signal']}"
            )
        with meta2:
            badge_cls = "badge-high" if lead_row["icp_score"] >= 8 else "badge-med"
            st.markdown(
                f"<div style='text-align:right;'><span class='{badge_cls}'>ICP Fit: {lead_row['icp_score']}/10 ({lead_row['icp_tier']})</span></div>",
                unsafe_allow_html=True,
            )

        tab_intel, tab_cold, tab_li, tab_fu = st.tabs(
            ["🔍 Account Intelligence", "📧 Cold Email", "💼 LinkedIn Note", "🔁 Day-4 Follow-Up"]
        )
        with tab_intel:
            st.markdown(f"**Niche Summary:** {lead_row['niche_summary']}")
            st.markdown(f"**Identified Pain Points:**\n{lead_row['key_pain_points']}")
            st.markdown(f"**ICP Reasoning:** {lead_row['icp_reasoning']}")
            st.info(f"**Personalization Hook:** {lead_row['personalization_hook']}")

        with tab_cold:
            st.markdown(f"**Subject:** `{lead_row['cold_email_subject']}`")
            st.markdown(f"<div class='copy-box'>{lead_row['cold_email_body']}</div>", unsafe_allow_html=True)

        with tab_li:
            note = str(lead_row["linkedin_note"])
            st.caption(f"Character count: {len(note)} / 300")
            st.markdown(f"<div class='copy-box'>{note}</div>", unsafe_allow_html=True)

        with tab_fu:
            st.markdown(f"**Subject:** `{lead_row['followup_subject']}`")
            st.markdown(f"<div class='copy-box'>{lead_row['followup_body']}</div>", unsafe_allow_html=True)
