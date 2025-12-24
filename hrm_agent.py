import os
import streamlit as st
from openai import OpenAI

# -----------------------------
# Groq Client
# -----------------------------
def get_client():
    api_key = os.getenv("GROQ_API_KEY") or st.secrets.get("GROQ_API_KEY")
    base_url = os.getenv("GROQ_BASE_URL") or st.secrets.get(
        "GROQ_BASE_URL", "https://api.groq.com/openai/v1"
    )

    if not api_key:
        raise RuntimeError("GROQ_API_KEY not found")

    return OpenAI(api_key=api_key, base_url=base_url)


def get_model():
    return os.getenv("GROQ_MODEL") or st.secrets.get(
        "GROQ_MODEL", "llama-3.3-70b-versatile"
    )


client = get_client()
model = get_model()

# -----------------------------
# LLM Helper
# -----------------------------
def ask_llm(prompt: str) -> str:
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content

# -----------------------------
# Agents
# -----------------------------
def hr_feedback_agent(feedback_text):
    prompt = f"""
You are an HR Employee Sentiment & Retention AI Agent.

Analyze this feedback:
{feedback_text}

Provide:
1. Sentiment
2. Key Issues
3. Suggestions
4. Attrition Risk
"""
    return ask_llm(prompt)


def topic_modeling_agent(feedback_list):
    prompt = f"""
Extract 3–5 key themes from the following employee feedback:
{feedback_list}

Provide theme name and summary.
"""
    return ask_llm(prompt)


def retention_report_agent(feedback_list):
    prompt = f"""
You are an Employee Retention Analyst.

Based on this feedback:
{feedback_list}

Create a structured retention report with:
- Pain Points
- Root Causes
- Recommended Actions
- Retention Impact
- Priority
"""
    return ask_llm(prompt)


def hr_chat_agent(query):
    prompt = f"""
You are an HR Assistant AI.

User question:
{query}

Respond professionally and clearly.
"""
    return ask_llm(prompt)
