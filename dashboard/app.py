import sys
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
    prepare_ai_context
)

from ai.executive_summary import generate_executive_summary
from ai.ai_chat import ask_business_question
from ai.business_advisor import generate_business_advice

# ----------------------------------------------------
# Page Config
# ----------------------------------------------------
st.set_page_config(
    page_title="Smart Sales Analyzer Pro",
    page_icon="📊",
    layout="wide"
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

# ----------------------------------------------------
# Title
# ----------------------------------------------------
st.title("🚀 Smart Sales Analyzer Pro v3")
st.caption("AI Powered Business Intelligence Platform")

st.divider()

st.subheader("📁 Upload Sales Dataset")

uploaded_file = st.file_uploader(
    "Upload your Excel file",
    type=["xlsx", "xls"]
)

if uploaded_file is not None:
    df = pd.read_excel(uploaded_file)
else:
    df = load_dashboard_data()

# ----------------------------------------------------
# Load Dataset
# ----------------------------------------------------
# df = load_dashboard_data()

# if df is None or len(df) == 0:
#   st.error("No dataset found.")
#    st.stop()

# ----------------------------------------------------
# Calculate KPIs
# ----------------------------------------------------
kpis = calculate_dashboard_kpis(df)

ai_context = prepare_ai_context(df, kpis)

st.subheader("📊 Business KPI Dashboard")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Revenue",
    f"₹ {kpis['Total Sales']:,.0f}"
)

col2.metric(
    "Profit",
    f"₹ {kpis['Total Profit']:,.0f}"
)

col3.metric(
    "Orders",
    f"{kpis['Total Orders']:,}"
)

col4.metric(
    "Profit Margin",
    f"{kpis['Profit Margin %']:.2f}%"
)

st.divider()



# ---------------------------------------------------
# AI EXECUTIVE SUMMARY
# ---------------------------------------------------

st.subheader("🤖 AI Business Intelligence")

if "ai_response" not in st.session_state:
    st.session_state["ai_response"] = None

if st.button(
    "🚀 Generate AI Executive Summary",
    use_container_width=True
):

    with st.spinner("Gemini is analyzing your business..."):

        ai_response = generate_executive_summary(ai_context)

        st.session_state["ai_response"] = ai_response

# ---------------------------------------------------
# SHOW AI RESPONSE
# ---------------------------------------------------

if st.session_state["ai_response"]:

    ai_response = st.session_state["ai_response"]

    st.success("✅ AI Analysis Complete")

    with st.container(border=True):

        st.markdown("## 🧠 AI Business Intelligence Report")

        tabs = st.tabs([
            "📈 Executive Summary",
            "💪 Strengths",
            "⚠ Risks",
            "🚀 Opportunities",
            "✅ Action Plan"
        ])

        sections = ai_response.split("###")

        summary = ""
        strengths = ""
        risks = ""
        opportunities = ""
        actions = ""

        for section in sections:

            section_lower = section.lower()

            if "strength" in section_lower:
                strengths = section.strip()

            elif "risk" in section_lower:
                risks = section.strip()

            elif "opportun" in section_lower:
                opportunities = section.strip()

            elif "action" in section_lower or "recommend" in section_lower:
                actions = section.strip()

            else:
                summary += section

        with tabs[0]:

            st.markdown(summary)

        with tabs[1]:

            if strengths:
                st.markdown(strengths)
            else:
                st.info("No strengths detected.")

        with tabs[2]:

            if risks:
                st.markdown(risks)
            else:
                st.info("No risks detected.")

        with tabs[3]:

            if opportunities:
                st.markdown(opportunities)
            else:
                st.info("No opportunities detected.")

        with tabs[4]:

            if actions:
                st.markdown(actions)
            else:
                st.info("No recommendations generated.")

st.divider()

# ---------------------------------------------------
# ASK YOUR DATA
# ---------------------------------------------------

st.subheader("💬 Ask Your Data")

question = st.text_input(
    "Ask a business question",
    placeholder="Example: Which region is underperforming?"
)

if "chat_response" not in st.session_state:
    st.session_state["chat_response"] = None

if st.button(
    "🤖 Ask AI",
    use_container_width=True
):

    if question.strip() == "":

        st.warning("Please enter a question.")

    else:

        with st.spinner("Thinking..."):

            chat_prompt = {

                "Question": question,

                "Revenue": f"₹ {kpis['Total Sales']:,.0f}",

                "Profit": f"₹ {kpis['Total Profit']:,.0f}",

                "Orders": f"{kpis['Total Orders']:,}",

                "Profit Margin": f"{kpis['Profit Margin %']}%",

                "Average Order Value": f"₹ {kpis['Average Order Value']:,.2f}",

                "Top Region": kpis["Best Region"],

                "Top Brand": kpis["Best Brand"]

            }

            response = ask_business_question(question,ai_context)

            st.session_state["chat_response"] = response

if st.session_state["chat_response"]:

    st.info(st.session_state["chat_response"])

st.divider()

st.subheader("🧠 AI Business Advisor")

if "business_advice" not in st.session_state:
    st.session_state["business_advice"] = None

if st.button("📈 Generate Business Advice", use_container_width=True):

    with st.spinner("Analyzing business strategy..."):

        advice = generate_business_advice(ai_context)

        st.session_state["business_advice"] = advice

if st.session_state["business_advice"]:

    st.success("AI Business Advisor")

    st.markdown(st.session_state["business_advice"])

# ---------------------------------------------------
# BUSINESS HEALTH
# ---------------------------------------------------

st.divider()

st.subheader("📈 Business Health")

score, status = business_health_score(kpis)

health_col1, health_col2 = st.columns(2)

with health_col1:

    st.metric(
        "Business Health Score",
        score
    )

with health_col2:

    st.write("### 📋 Business Status")

    if isinstance(status, dict):

        for key, value in status.items():

            st.write(f"**{key}** : {value}")

    else:

        st.success(status)

# ---------------------------------------------------
# BUSINESS INSIGHTS
# ---------------------------------------------------

st.divider()

st.subheader("📊 Rule Based Business Insights")

try:

    insights = generate_business_insights(df, kpis)

    if isinstance(insights, list):

        for item in insights:

            st.write("•", item)

    else:

        st.write(insights)

except Exception as e:

    st.warning(e)

# ---------------------------------------------------
# DATA PREVIEW
# ---------------------------------------------------

st.divider()

st.subheader("📋 Dataset Preview")

st.dataframe(
    df.head(20),
    use_container_width=True
)

# ---------------------------------------------------
# KPI DEBUG
# ---------------------------------------------------

with st.expander("🔍 Dashboard KPI Values"):

    st.write(kpis)