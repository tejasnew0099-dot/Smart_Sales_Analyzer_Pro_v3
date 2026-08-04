"""
LLM Engine
Production Ready Gemini Implementation
"""

import google.generativeai as genai

from ai.config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
)

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(GEMINI_MODEL)


def ask_llm(system_prompt: str, user_prompt: str) -> str:
    """
    Send prompt to Gemini and return response.
    """

    if not GEMINI_API_KEY:
        return "❌ Gemini API Key not found."

    try:

        prompt = f"""
{system_prompt}

{user_prompt}
"""

        response = model.generate_content(
            prompt,
            generation_config={
                "temperature": 0.2,
                "max_output_tokens": 800,
            },
        )

        if not response:
            return "❌ Empty response received from Gemini."

        if hasattr(response, "text") and response.text:
            return response.text

        return "❌ Gemini returned no text."

    except Exception as e:

        print("Gemini Error:", str(e))

        return f"❌ AI Error:\n{str(e)}"