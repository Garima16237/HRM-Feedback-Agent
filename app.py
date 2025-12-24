import streamlit as st
import io
from docx import Document
import re

from hrm_agent import (
    hr_feedback_agent,
    topic_modeling_agent,
    retention_report_agent,
    hr_chat_agent,
)

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="HRM AI Agent",
    layout="wide"
)

# -----------------------------
# SIDEBAR (LEFT – BRANDING)
# -----------------------------
with st.sidebar:
    st.image(
        "https://www.gartner.com/pi/vendorimages/compunnel_1697620403838.png",
        width=180
    )
    st.markdown(
        """
        ### Compunnel 
        📍 Noida, India  

        **HRM AI Agent Platform**  
        Intelligent employee feedback & retention analysis.
        """
    )
    st.divider()
    st.caption("© 2025 Compunnel")

# -----------------------------
# MAIN TITLE
# -----------------------------
st.title("HRM Employee Feedback AI Agent")
st.write(
    "AI-powered system for employee sentiment, topic insights, retention risk, and HR assistance."
)

# -----------------------------
# TABS
# -----------------------------
tab1, tab2, tab3, tab4 = st.tabs(
    [
        "🧠 Sentiment Analysis",
        "📌 Topic Modeling",
        "📊 Retention Report",
        "💬 HR Chat Assistant",
    ]
)

# -----------------------------
# UTIL: Clean Markdown
# -----------------------------
def clean_markdown(text: str) -> str:
    text = re.sub(r"^#+\s*", "", text, flags=re.MULTILINE)
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"\*(.*?)\*", r"\1", text)
    return text.strip()

# -----------------------------
# UTIL: DOCX Generator
# -----------------------------
def generate_retention_docx(report_text: str):
    clean_text = clean_markdown(report_text)
    doc = Document()
    doc.add_heading("Employee Retention Report", level=1)

    for line in clean_text.split("\n"):
        doc.add_paragraph(line)

    buffer = io.BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer

# ----------------------------------------------------
# TAB 1 – SENTIMENT ANALYSIS
# ----------------------------------------------------
with tab1:
    st.header("🧠 Employee Sentiment Analysis")

    feedback_text = st.text_area(
        "Enter employee feedback",
        height=180
    )

    if st.button("Analyze Sentiment"):
        if feedback_text.strip():
            result = hr_feedback_agent(feedback_text)
            st.success("Analysis Completed")
            st.write(result)
        else:
            st.warning("Please enter feedback text.")

# ----------------------------------------------------
# TAB 2 – TOPIC MODELING
# ----------------------------------------------------
with tab2:
    st.header("📌 Topic Modeling")

    feedbacks = st.text_area(
        "Enter multiple feedback entries (one per line)",
        height=200
    )

    if st.button("Extract Topics"):
        lines = [f.strip() for f in feedbacks.split("\n") if f.strip()]
        if lines:
            result = topic_modeling_agent(lines)
            st.success("Topics Identified")
            st.write(result)
        else:
            st.warning("Please enter at least one feedback.")

# ----------------------------------------------------
# TAB 3 – RETENTION REPORT + DOCX DOWNLOAD
# ----------------------------------------------------
with tab3:
    st.header("📊 Employee Retention Report")

    feedbacks_ret = st.text_area(
        "Enter feedback list (one per line)",
        height=220
    )

    if "retention_result" not in st.session_state:
        st.session_state.retention_result = None

    if st.button("Generate Retention Report"):
        lines = [f.strip() for f in feedbacks_ret.split("\n") if f.strip()]
        if lines:
            result = retention_report_agent(lines)
            st.session_state.retention_result = result
            st.success("Retention Report Generated")
            st.write(result)
        else:
            st.warning("Please enter feedback.")

    # DOWNLOAD OPTION
    if st.session_state.retention_result:
        st.markdown("---")
        docx_buffer = generate_retention_docx(
            st.session_state.retention_result
        )
        st.download_button(
            label="📥 Download Retention Report (DOCX)",
            data=docx_buffer,
            file_name="Employee_Retention_Report.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )

# ----------------------------------------------------
# TAB 4 – HR CHAT ASSISTANT
# ----------------------------------------------------
with tab4:
    st.header("💬 HR Chat Assistant")

    query = st.text_input(
        "Ask HR-related questions (policies, engagement, attrition, etc.)"
    )

    if st.button("Ask HR AI"):
        if query.strip():
            answer = hr_chat_agent(query)
            st.write(answer)
        else:
            st.warning("Please enter a question.")
