"""
Twitter/X scraper implementation.

Version 1:
- Opens X
- Searches a keyword
- Verifies navigation

No scrolling.
No extraction.
"""

from __future__ import annotations

from urllib.parse import quote_plus

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from src.core.browser import BrowserManager
from src.core.exceptions import ScrapingError
from src.scraper.base_scraper import BaseScraper
from src.models import Tweet
from src.utils import get_logger


class TwitterScraper(BaseScraper):
    """
    Twitter/X scraper.

    Responsible only for browser navigation.
    """

    BASE_URL = "https://x.com"

    SEARCH_URL = (
        "https://x.com/search?q={query}"
        "&src=typed_query&f=live"
    )

    def __init__(self, browser: BrowserManager) -> None:
        self._browser = browser
        self._driver = browser.get_driver()
        self._logger = get_logger()

    def start(self) -> None:
        """
        Open X homepage.
        """

        try:
            self._logger.info("Opening X homepage...")

            self._driver.get(self.BASE_URL)

            WebDriverWait(self._driver, 20).until(
                lambda driver: driver.execute_script(
                    "return document.readyState"
                ) == "complete"
            )

            self._logger.info(
                f"Current URL : {self._driver.current_url}"
            )

            self._logger.info(
                f"Page Title  : {self._driver.title}"
            )

            self._logger.success("X homepage loaded.")

        except Exception as error:
            self._logger.exception(error)

            raise ScrapingError(
                "Failed to open X homepage."
            ) from error

    def search(self, keyword: str) -> None:
        """
        Open X live search results.
        """

        try:

            url = self.SEARCH_URL.format(
                query=quote_plus(keyword)
            )

            self._logger.info(
                f"Searching keyword: {keyword}"
            )

            self._driver.get(url)

            WebDriverWait(self._driver, 20).until(
                lambda driver: driver.execute_script(
                    "return document.readyState"
                ) == "complete"
            )

            self._logger.info(
                f"Current URL : {self._driver.current_url}"
            )

            self._logger.info(
                f"Page Title  : {self._driver.title}"
            )

            # Wait until tweet timeline appears
            WebDriverWait(self._driver, 20).until(
                EC.presence_of_element_located(
                    (By.TAG_NAME, "article")
                )
            )

            self._logger.success(
                "Search page loaded successfully."
            )

        except Exception as error:

            self._logger.exception(error)

            raise ScrapingError(
                f"Failed to search keyword '{keyword}'."
            ) from error

    def scrape(self, keyword: str) -> list[Tweet]:
        """
        Placeholder.

        Will be implemented after
        ScrollManager + Extractor.
        """

        raise NotImplementedError(
            "Scrape pipeline not implemented yet."
        )

    def stop(self) -> None:
        """
        BrowserManager owns browser lifecycle.
        """

        return