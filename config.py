"""
config.py
Smart Sales Analyzer Pro v3
"""

from pathlib import Path

# -------------------------------------------------
# Project Paths
# -------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"
ASSETS_DIR = BASE_DIR / "assets"

# -------------------------------------------------
# Files
# -------------------------------------------------

SALES_DATA_FILE = DATA_DIR / "Sales_Data.csv"

# -------------------------------------------------
# Dashboard
# -------------------------------------------------

PROJECT_NAME = "Smart Sales Analyzer Pro"

PAGE_TITLE = "Smart Sales Analyzer Pro"

PAGE_ICON = "📊"