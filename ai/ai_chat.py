"""
AI Chat Agent
Smart Sales Analyzer Pro v3
"""

from ai.llm_engine import ask_llm
from ai.prompts import AI_CHAT_PROMPT


def ask_business_question(question: str, business_data: dict) -> str:
    """
    Answers a user's business question using available KPI data.
    """

    prompt = AI_CHAT_PROMPT + "\n\n"

    prompt += "Business KPI Data\n"
    prompt += "-----------------\n"

    for key, value in business_data.items():
        prompt += f"{key}: {value}\n"

    prompt += "\n"

    prompt += "User Question\n"
    prompt += "-------------\n"
    prompt += question

    return ask_llm(prompt)