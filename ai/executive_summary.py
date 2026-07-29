"""
Executive AI Summary
"""

from ai.llm_engine import ask_llm
from ai.prompts import EXECUTIVE_SUMMARY_PROMPT


def generate_executive_summary(kpi_data: dict):

    business_context = f"""

Revenue : {kpi_data.get("Revenue")}

Profit : {kpi_data.get("Profit")}

Profit Margin : {kpi_data.get("Profit Margin")}

Orders : {kpi_data.get("Orders")}

Average Order Value : {kpi_data.get("Average Order Value")}

Top Region : {kpi_data.get("Top Region")}

Top Brand : {kpi_data.get("Top Brand")}

Top Category : {kpi_data.get("Top Category")}

Business Health : {kpi_data.get("Business Health")}
"""

    return ask_llm(
        EXECUTIVE_SUMMARY_PROMPT,
        business_context
    )