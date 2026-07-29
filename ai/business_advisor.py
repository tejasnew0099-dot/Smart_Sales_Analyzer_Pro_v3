"""
Business Advisor Agent
Smart Sales Analyzer Pro v3
"""

from ai.llm_engine import ask_llm
from ai.prompts import BUSINESS_ADVISOR_PROMPT


def generate_business_advice(business_data: dict) -> str:
    """
    Generates strategic business recommendations
    using available KPI data.
    """

    prompt = BUSINESS_ADVISOR_PROMPT + "\n\n"

    prompt += "Business KPI Data\n"
    prompt += "-----------------\n"

    for key, value in business_data.items():
        prompt += f"{key}: {value}\n"

    prompt += """

Please generate a professional management advisory report.

"""

    return ask_llm(prompt)