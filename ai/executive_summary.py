"""
Executive AI Summary
"""

from ai.llm_engine import ask_llm
from ai.prompts import EXECUTIVE_SUMMARY_PROMPT


def generate_executive_summary(ai_context: str):

    return ask_llm(
        EXECUTIVE_SUMMARY_PROMPT,
        ai_context
    )