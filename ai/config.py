"""
AI Configuration
Supports Gemini
"""

from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent.parent

# Load local .env (ignored on Streamlit Cloud)
load_dotenv(BASE_DIR / ".env")

# AI Provider
AI_PROVIDER = os.getenv("AI_PROVIDER", "gemini").lower()

# Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Model
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

# Debug (temporary)
print("GEMINI KEY:", GEMINI_API_KEY[:10] if GEMINI_API_KEY else "NOT FOUND")
print("MODEL:", GEMINI_MODEL)