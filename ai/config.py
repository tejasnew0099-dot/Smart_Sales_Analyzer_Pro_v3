"""
AI Configuration
Supports OpenAI and Gemini
"""

from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# Choose provider
AI_PROVIDER = os.getenv("AI_PROVIDER", "gemini").lower()

# OpenAI
#OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Models
#OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-5.5")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")