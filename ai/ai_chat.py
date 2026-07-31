"""
AI Chat Agent
Smart Sales Analyzer Pro v3
"""

from ai.llm_engine import ask_llm
from ai.prompts import ASK_AI_PROMPT


def ask_business_question(question: str, ai_context: str) -> str:
    """
    Answer business questions using prepared AI context.
    """

    user_prompt = f"""
Business Data

{ai_context}

----------------------------

User Question:

{question}

Answer only based on the business data provided.
If information is unavailable, clearly state that.
Provide practical business insights where possible.
"""

    return ask_llm(
        ASK_AI_PROMPT,
        user_prompt
    )