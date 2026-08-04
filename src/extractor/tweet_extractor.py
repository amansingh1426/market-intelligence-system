"""
Extract tweets from the current X page.
"""

from __future__ import annotations

from datetime import datetime

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from src.models import Tweet
from src.utils import get_logger


class TweetExtractor:
    """
    Extract tweets from loaded X search results.
    """

    def __init__(self, driver: WebDriver) -> None:

        self._driver = driver
        self._logger = get_logger()

    def extract(
        self,
        keyword: str,
    ) -> list[Tweet]:
        """
        Extract all visible tweets.
        """

        tweets: list[Tweet] = []
        seen: set[str] = set()

        articles = self._driver.find_elements(
            By.TAG_NAME,
            "article",
        )

        self._logger.info(
            f"Found {len(articles)} tweet elements."
        )

        for article in articles:

            try:

                # Username
                try:
                    username = article.find_element(
                        By.XPATH,
                        ".//div[@data-testid='User-Name']//span"
                    ).text
                except Exception:
                    username = "Unknown"

                # Tweet text
                try:
                    text = article.find_element(
                        By.XPATH,
                        ".//*[@data-testid='tweetText']"
                    ).text
                except Exception:
                    continue

                if text in seen:
                    continue

                seen.add(text)

                # Timestamp
                try:
                    time_element = article.find_element(
                        By.TAG_NAME,
                        "time"
                    )

                    timestamp = datetime.fromisoformat(
                        time_element.get_attribute("datetime").replace("Z", "+00:00")
                    )

                except Exception:
                    timestamp = datetime.now()

                tweet = Tweet(
                    username=username,
                    text=text,
                    timestamp=timestamp,
                    keyword=keyword,
                )

                tweets.append(tweet)

            except Exception:
                continue

        self._logger.success(
            f"Extracted {len(tweets)} tweets."
        )

        return tweets