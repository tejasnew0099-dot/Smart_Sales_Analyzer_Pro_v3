import sys
import re
from pathlib import Path

# ----------------------------------------------------
# Project Root
# ----------------------------------------------------

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))


# ----------------------------------------------------
# Imports
# ----------------------------------------------------

import streamlit as st
import pandas as pd

from dashboard.dashboard_engine import (
    load_dashboard_data,
    calculate_dashboard_kpis,
    generate_business_insights,
    business_health_score,
    prepare_ai_context,
)

from dashboard.column_mapper import (
    show_mapping_ui,
)

from ai.executive_summary import (
    generate_executive_summary,
)

from ai.ai_chat import (
    ask_business_question,
)

from ai.business_advisor import (
    generate_business_advice,
)


# ----------------------------------------------------
# Page Config
# ----------------------------------------------------

st.set_page_config(
    page_title="Smart Sales Analyzer Pro",
    page_icon="📊",
    layout="wide",
)


# ----------------------------------------------------
# Session State
# ----------------------------------------------------

if "summary" not in st.session_state:
    st.session_state.summary = ""

if "chat_answer" not in st.session_state:
    st.session_state.chat_answer = ""

if "business_advice" not in st.session_state:
    st.session_state.business_advice = ""

if "ai_response" not in st.session_state:
    st.session_state.ai_response = None

if "chat_response" not in st.session_state:
    st.session_state.chat_response = None

if "mapping_confirmed" not in st.session_state:
    st.session_state.mapping_confirmed = False

if "mapped_dataframe" not in st.session_state:
    st.session_state.mapped_dataframe = None

if "mapping_signature" not in st.session_state:
    st.session_state.mapping_signature = None


# ----------------------------------------------------
# Title
# ----------------------------------------------------

st.title(
    "🚀 Smart Sales Analyzer Pro v3"
)

st.caption(
    "AI Powered Business Intelligence Platform"
)

st.divider()


# ====================================================
# DATA UPLOAD
# ====================================================

st.subheader(
    "📁 Upload Sales Dataset"
)

uploaded_file = st.file_uploader(
    "Upload your Excel file",
    type=[
        "xlsx",
        "xls",
    ],
    help=(
        "Upload sales data from retail, "
        "e-commerce, B2B, IT solutions, "
        "SaaS, distribution or services companies."
    ),
)


# ----------------------------------------------------
# Load uploaded dataset
# ----------------------------------------------------

if uploaded_file is not None:

    try:

        raw_df = pd.read_excel(
            uploaded_file
        )

    except Exception as e:

        st.error(
            f"❌ Unable to read Excel file: {e}"
        )

        st.stop()

else:

    raw_df = load_dashboard_data()


# ----------------------------------------------------
# Empty dataset check
# ----------------------------------------------------

if raw_df is None or len(raw_df) == 0:

    st.error(
        "❌ No usable dataset found."
    )

    st.stop()


# ====================================================
# UNIVERSAL COLUMN MAPPING
# ====================================================

if uploaded_file is not None:

    # ------------------------------------------------
    # Create a signature for uploaded dataset
    # ------------------------------------------------

    current_signature = (
        uploaded_file.name,
        uploaded_file.size,
        tuple(raw_df.columns),
    )

    # ------------------------------------------------
    # Reset mapping when a different file is uploaded
    # ------------------------------------------------

    if (
        st.session_state.mapping_signature
        != current_signature
    ):

        st.session_state.mapping_signature = (
            current_signature
        )

        st.session_state.mapping_confirmed = False

        st.session_state.mapped_dataframe = None

        st.session_state.ai_response = None

        st.session_state.chat_response = None

        st.session_state.business_advice = None


    # ------------------------------------------------
    # Mapping
    # ------------------------------------------------

    if not st.session_state.mapping_confirmed:

        standardized_df, mapping_df, confirmed = (
            show_mapping_ui(
                raw_df
            )
        )

        if not confirmed:

            st.info(
                "👆 Review the detected column mappings "
                "and click **Confirm Mapping & Analyze Dataset** "
                "to continue."
            )

            st.stop()

        st.session_state.mapped_dataframe = (
            standardized_df
        )

        st.session_state.mapping_confirmed = True

        # Streamlit rerun to continue with mapped data
        st.rerun()


    df = st.session_state.mapped_dataframe

else:

    df = raw_df


# ====================================================
# DATA VALIDATION
# ====================================================

if df is None or len(df) == 0:

    st.error(
        "❌ Dataset contains no rows."
    )

    st.stop()


# ====================================================
# CALCULATE KPIs
# ====================================================

try:

    kpis = calculate_dashboard_kpis(
        df
    )

except Exception as e:

    st.error(
        "❌ Unable to calculate dashboard KPIs."
    )

    st.exception(e)

    st.stop()


# ====================================================
# AI CONTEXT
# ====================================================

try:

    ai_context = prepare_ai_context(
        df,
        kpis,
    )

except Exception as e:

    st.error(
        "❌ Unable to prepare AI business context."
    )

    st.exception(e)

    st.stop()


# ====================================================
# BUSINESS KPI DASHBOARD
# ====================================================

st.subheader(
    "📊 Business KPI Dashboard"
)

col1, col2, col3, col4 = st.columns(4)


with col1:

    st.metric(
        "Revenue",
        f"₹ {kpis['Total Sales']:,.0f}",
    )


with col2:

    st.metric(
        "Profit",
        f"₹ {kpis['Total Profit']:,.0f}",
    )


with col3:

    st.metric(
        "Orders",
        f"{kpis['Total Orders']:,}",
    )


with col4:

    st.metric(
        "Profit Margin",
        f"{kpis['Profit Margin %']:.2f}%",
    )


# ====================================================
# DATASET INFORMATION
# ====================================================

st.caption(
    f"📋 {len(df):,} rows loaded | "
    f"{len(df.columns):,} standardized columns"
)


st.divider()


# ====================================================
# AI EXECUTIVE SUMMARY
# ====================================================

st.subheader(
    "🤖 AI Business Intelligence"
)


if st.button(
    "🚀 Generate AI Executive Summary",
    use_container_width=True,
):

    with st.spinner(
        "AI is analyzing your business..."
    ):

        try:

            ai_response = (
                generate_executive_summary(
                    ai_context
                )
            )

            st.session_state.ai_response = (
                ai_response
            )

        except Exception as e:

            st.session_state.ai_response = (
                f"❌ AI Error: {e}"
            )


# ====================================================
# SHOW AI REPORT
# ====================================================

if st.session_state.ai_response:

    ai_response = st.session_state.ai_response

    if str(ai_response).startswith("❌ AI Error:"):

        st.error(
            ai_response
        )

    else:

        st.success(
            "✅ AI Analysis Complete"
        )

        with st.container(
            border=True
        ):

            st.markdown(
                "## 🧠 AI Business Intelligence Report"
            )

            tabs = st.tabs(
                [
                    "📈 Executive Summary",
                    "💪 Strengths",
                    "⚠ Risks",
                    "🚀 Opportunities",
                    "✅ Action Plan",
                ]
            )

            # ------------------------------------------------
            # Normalize AI headings
            # ------------------------------------------------

            def normalize_heading(text):

                text = str(text).strip()

                # Remove markdown heading symbols
                text = re.sub(
                    r"^#{1,6}\s*",
                    "",
                    text
                )

                # Remove bullet markers
                text = re.sub(
                    r"^[-*•]\s*",
                    "",
                    text
                )

                # Remove numbered heading markers
                text = re.sub(
                    r"^\d+[\.)]\s*",
                    "",
                    text
                )

                # Remove bold markdown around the whole heading
                text = re.sub(
                    r"^\*\*(.*?)\*\*$",
                    r"\1",
                    text
                )

                # Remove trailing colon
                text = text.rstrip(":")

                # Normalize spaces
                text = re.sub(
                    r"\s+",
                    " ",
                    text
                )

                return text.strip().lower()

            # ------------------------------------------------
            # Parse sections
            # ------------------------------------------------

            sections = {
                "executive": [],
                "strengths": [],
                "risks": [],
                "opportunities": [],
                "actions": [],
            }

            current_section = "executive"

            for line in str(ai_response).splitlines():

                stripped = line.strip()

                if not stripped:
                    # Preserve a little spacing inside sections
                    if sections[current_section]:
                        sections[current_section].append("")
                    continue

                normalized = normalize_heading(
                    stripped
                )

                # Executive Summary
                if normalized in {
                    "executive summary",
                    "summary",
                }:

                    current_section = "executive"
                    continue

                # Strengths
                elif normalized in {
                    "strength",
                    "strengths",
                    "key strength",
                    "key strengths",
                }:

                    current_section = "strengths"
                    continue

                # Risks
                elif normalized in {
                    "risk",
                    "risks",
                    "business risk",
                    "business risks",
                }:

                    current_section = "risks"
                    continue

                # Opportunities
                elif normalized in {
                    "opportunity",
                    "opportunities",
                    "growth opportunity",
                    "growth opportunities",
                }:

                    current_section = "opportunities"
                    continue

                # Action Plan / Recommendations
                elif normalized in {
                    "action",
                    "actions",
                    "action plan",
                    "recommendation",
                    "recommendations",
                    "recommended actions",
                }:

                    current_section = "actions"
                    continue

                # ------------------------------------------------
                # Store content under current section
                # ------------------------------------------------

                sections[current_section].append(
                    line
                )

            # ------------------------------------------------
            # Convert sections to markdown
            # ------------------------------------------------

            def clean_section(lines):

                # Remove empty lines from beginning/end,
                # while preserving useful spacing inside.
                while lines and not lines[0].strip():
                    lines.pop(0)

                while lines and not lines[-1].strip():
                    lines.pop()

                return "\n".join(lines).strip()

            summary = clean_section(
                sections["executive"]
            )

            strengths = clean_section(
                sections["strengths"]
            )

            risks = clean_section(
                sections["risks"]
            )

            opportunities = clean_section(
                sections["opportunities"]
            )

            actions = clean_section(
                sections["actions"]
            )

            # ------------------------------------------------
            # Safety fallback
            # ------------------------------------------------

            content_sections_found = any(
                [
                    strengths,
                    risks,
                    opportunities,
                    actions,
                ]
            )

            if not content_sections_found:

                summary = str(
                    ai_response
                ).strip()

            # ------------------------------------------------
            # EXECUTIVE SUMMARY
            # ------------------------------------------------

            with tabs[0]:

                if summary:

                    st.markdown(
                        summary
                    )

                else:

                    st.info(
                        "No executive summary detected."
                    )

            # ------------------------------------------------
            # STRENGTHS
            # ------------------------------------------------

            with tabs[1]:

                if strengths:

                    st.markdown(
                        strengths
                    )

                else:

                    st.info(
                        "No strengths detected."
                    )

            # ------------------------------------------------
            # RISKS
            # ------------------------------------------------

            with tabs[2]:

                if risks:

                    st.markdown(
                        risks
                    )

                else:

                    st.info(
                        "No risks detected."
                    )

            # ------------------------------------------------
            # OPPORTUNITIES
            # ------------------------------------------------

            with tabs[3]:

                if opportunities:

                    st.markdown(
                        opportunities
                    )

                else:

                    st.info(
                        "No opportunities detected."
                    )

            # ------------------------------------------------
            # ACTION PLAN
            # ------------------------------------------------

            with tabs[4]:

                if actions:

                    st.markdown(
                        actions
                    )

                else:

                    st.info(
                        "No action plan detected."
                    )


# ====================================================
# ASK YOUR DATA
# ====================================================

st.subheader(
    "💬 Ask Your Data"
)


question = st.text_input(
    "Ask a business question",
    placeholder=(
        "Example: Which product has the highest sales?"
    ),
)


if st.button(
    "🤖 Ask AI",
    use_container_width=True,
):

    if question.strip() == "":

        st.warning(
            "Please enter a question."
        )

    else:

        with st.spinner(
            "AI is analyzing your question..."
        ):

            try:

                response = (
                    ask_business_question(
                        question,
                        ai_context,
                    )
                )

                st.session_state.chat_response = (
                    response
                )

            except Exception as e:

                st.session_state.chat_response = (
                    f"❌ AI Error: {e}"
                )


if st.session_state.chat_response:

    response = (
        st.session_state.chat_response
    )

    if str(response).startswith(
        "❌ AI Error:"
    ):

        st.error(
            response
        )

    else:

        st.info(
            response
        )


st.divider()


# ====================================================
# AI BUSINESS ADVISOR
# ====================================================

st.subheader(
    "🧠 AI Business Advisor"
)


if st.button(
    "📈 Generate Business Advice",
    use_container_width=True,
):

    with st.spinner(
        "Analyzing business strategy..."
    ):

        try:

            advice = (
                generate_business_advice(
                    ai_context
                )
            )

            st.session_state.business_advice = (
                advice
            )

        except Exception as e:

            st.session_state.business_advice = (
                f"❌ AI Error: {e}"
            )


if st.session_state.business_advice:

    advice = (
        st.session_state.business_advice
    )

    if str(advice).startswith(
        "❌ AI Error:"
    ):

        st.error(
            advice
        )

    else:

        st.success(
            "AI Business Advisor"
        )

        st.markdown(
            advice
        )


# ====================================================
# BUSINESS HEALTH
# ====================================================

st.divider()

st.subheader(
    "📈 Business Health"
)


try:

    score, status = (
        business_health_score(
            kpis
        )
    )

    health_col1, health_col2 = (
        st.columns(2)
    )


    with health_col1:

        st.metric(
            "Business Health Score",
            score,
        )


    with health_col2:

        st.write(
            "### 📋 Business Status"
        )

        if isinstance(
            status,
            dict,
        ):

            for key, value in status.items():

                st.write(
                    f"**{key}** : {value}"
                )

        else:

            st.success(
                status
            )

except Exception as e:

    st.warning(
        f"Unable to calculate business health: {e}"
    )


# ====================================================
# RULE-BASED BUSINESS INSIGHTS
# ====================================================

st.divider()

st.subheader(
    "📊 Rule Based Business Insights"
)


try:

    insights = (
        generate_business_insights(
            df,
            kpis,
        )
    )

    if isinstance(
        insights,
        list,
    ):

        for item in insights:

            st.write(
                "•",
                item,
            )

    else:

        st.write(
            insights
        )

except Exception as e:

    st.warning(
        f"Unable to generate insights: {e}"
    )


# ====================================================
# DATA PREVIEW
# ====================================================

st.divider()

st.subheader(
    "📋 Dataset Preview"
)


st.dataframe(
    df.head(20),
    use_container_width=True,
)


# ====================================================
# KPI DEBUG
# ====================================================

with st.expander(
    "🔍 Dashboard KPI Values"
):

    st.write(
        kpis
    )


# ====================================================
# STANDARDIZED COLUMN LIST
# ====================================================

with st.expander(
    "🔍 Standardized Dataset Columns"
):

    st.write(
        list(df.columns)
    )