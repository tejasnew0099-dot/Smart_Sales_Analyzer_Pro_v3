"""
LLM Engine
Groq
"""

from groq import Groq

from ai.config import (
    GROQ_API_KEY,
    GROQ_MODEL,
)

client = Groq(api_key=GROQ_API_KEY)


def ask_llm(system_prompt: str, user_prompt: str) -> str:

    if not GROQ_API_KEY:
        return "❌ Groq API Key not found."

    try:

        completion = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                },
            ],
            temperature=0.3,
        )

        return completion.choices[0].message.content

    except Exception as e:

        print(e)

        return f"❌ AI Error:\n{e}"