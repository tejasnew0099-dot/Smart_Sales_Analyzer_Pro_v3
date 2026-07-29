"""
LLM Engine
Gemini Implementation
"""

import google.generativeai as genai

from ai.config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
)

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(GEMINI_MODEL)


def ask_llm(system_prompt: str, user_prompt: str) -> str:
    """
    Send prompt to Gemini
    """

    try:

        prompt = f"""
{system_prompt}

{user_prompt}
"""

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:

        return f"AI Error: {e}"