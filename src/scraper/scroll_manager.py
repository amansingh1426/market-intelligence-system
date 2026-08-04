"""
Scroll manager for X pages.
"""

from __future__ import annotations

import time

from selenium.webdriver.remote.webdriver import WebDriver

from src.utils import get_logger


class ScrollManager:
    """
    Handles page scrolling until no more content loads.
    """

    def __init__(
        self,
        driver: WebDriver,
        scroll_delay: float = 2.0,
    ) -> None:

        self._driver = driver
        self._delay = scroll_delay
        self._logger = get_logger()

    def scroll(
        self,
        max_scrolls: int = 100,
        idle_limit: int = 3,
    ) -> None:
        """
        Scroll until no new content appears.
        """

        last_height = self._driver.execute_script(
            "return document.body.scrollHeight"
        )

        idle_count = 0

        for scroll in range(max_scrolls):

            self._logger.info(
                f"Scroll {scroll + 1}/{max_scrolls}"
            )

            self._driver.execute_script(
                "window.scrollTo(0, document.body.scrollHeight);"
            )

            time.sleep(self._delay)

            new_height = self._driver.execute_script(
                "return document.body.scrollHeight"
            )

            if new_height == last_height:

                idle_count += 1

                self._logger.info(
                    f"No new content ({idle_count}/{idle_limit})"
                )

                if idle_count >= idle_limit:

                    self._logger.success(
                        "Reached end of page."
                    )

                    break

            else:

                idle_count = 0
                last_height = new_height