"""
Application configuration.

Loads configuration values from environment variables.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


class Config:
    """
    Central configuration class.
    """

    # Browser settings
    HEADLESS = os.getenv("HEADLESS", "False").lower() == "true"

    BROWSER_TIMEOUT = int(
        os.getenv(
            "BROWSER_TIMEOUT",
            "20",
        )
    )

    # Scraping settings
    MAX_TWEETS = int(
        os.getenv(
            "MAX_TWEETS",
            "2000",
        )
    )

    SCROLL_DELAY = float(
        os.getenv(
            "SCROLL_DELAY",
            "2",
        )
    )

    MAX_SCROLL_ATTEMPTS = int(
        os.getenv(
            "MAX_SCROLL_ATTEMPTS",
            "500",
        )
    )

    # Logging
    LOG_LEVEL = os.getenv(
        "LOG_LEVEL",
        "INFO",
    )

    # Output
    OUTPUT_FORMAT = os.getenv(
        "OUTPUT_FORMAT",
        "parquet",
    )
    USE_CHROME_PROFILE = (
    os.getenv("USE_CHROME_PROFILE", "False").lower() == "true"
)

CHROME_PROFILE = os.getenv(
    "CHROME_PROFILE",
    "Default",
)