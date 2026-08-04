"""
Application-wide constants.
"""

from pathlib import Path

# ----------------------------
# Project Paths
# ----------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
PARQUET_DATA_DIR = DATA_DIR / "parquet"

LOG_DIR = PROJECT_ROOT / "logs"
OUTPUT_DIR = PROJECT_ROOT / "outputs"

# ----------------------------
# Twitter
# ----------------------------

BASE_URL = "https://x.com"

SEARCH_URL = "https://x.com/search?q={query}&src=typed_query&f=live"

DEFAULT_MAX_TWEETS = 2000

DEFAULT_SCROLL_DELAY = 2

DEFAULT_TIMEOUT = 20
