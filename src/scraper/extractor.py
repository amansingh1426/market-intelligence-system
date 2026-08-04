"""
Tweet extraction module.
"""

from __future__ import annotations

from datetime import datetime

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from src.models import Tweet
from src.utils import get_logger


class TweetExtractor:
    """
    Extract Tweet objects from loaded tweet articles.
    """

    def __init__(self, driver: WebDriver):

        self._driver = driver
        self._logger = get_logger()

    def extract(self, keyword: str) -> list[Tweet]:
        """
        Extract visible tweets.
        """

        tweets: list[Tweet] = []

        articles = self._driver.find_elements(
            By.TAG_NAME,
            "article",
        )

        self._logger.info(
            f"Found {len(articles)} tweet articles."
        )

        for article in articles:

            try:

                text = article.text.strip()

                if not text:
                    continue

                username = "Unknown"

                try:
                    username = article.find_element(
                        By.CSS_SELECTOR,
                        '[data-testid="User-Name"]'
                    ).text.split("\n")[0]

                except Exception:
                    pass

                tweet = Tweet(
                    username=username,
                    text=text,
                    timestamp=datetime.now(),
                    keyword=keyword,
                )

                tweets.append(tweet)

            except Exception as error:

                self._logger.warning(
                    f"Skipping tweet: {error}"
                )

        self._logger.success(
            f"Extracted {len(tweets)} tweets."
        )

        return tweets