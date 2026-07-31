"""
Business Advisor Agent
Smart Sales Analyzer Pro v3
"""

from ai.llm_engine import ask_llm
from ai.prompts import BUSINESS_ADVISOR_PROMPT


def generate_business_advice(ai_context: str) -> str:
    """
    Generate strategic business recommendations.
    """

    return ask_llm(
        BUSINESS_ADVISOR_PROMPT,
        ai_context
    )