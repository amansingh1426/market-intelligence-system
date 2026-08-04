"""
Browser management for the Market Intelligence System.
"""

from __future__ import annotations

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from src.config.config import Config
from src.config.constants import DEFAULT_TIMEOUT
from src.core.exceptions import BrowserInitializationError
from src.utils import get_logger


class BrowserManager:
    """
    Creates and manages the Selenium Chrome browser.
    """

    def __init__(self) -> None:
        self._driver: webdriver.Chrome | None = None
        self._logger = get_logger()

    def _build_options(self) -> Options:
        """
        Configure Chrome options.
        """

        options = Options()

        if Config.HEADLESS:
            options.add_argument("--headless=new")

        options.add_argument("--start-maximized")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-popup-blocking")
        options.add_argument("--disable-infobars")
        options.add_argument("--disable-blink-features=AutomationControlled")

        return options

    def _build_service(self) -> Service:
        """
        Configure ChromeDriver service.
        """

        return Service(
            ChromeDriverManager().install()
        )

    def _create_driver(self) -> webdriver.Chrome:
        """
        Create or attach to Chrome WebDriver.
        """

        options = self._build_options()

        if Config.USE_CHROME_PROFILE:
            # Attach to an already running Chrome
            options.debugger_address = "127.0.0.1:9222"

            driver = webdriver.Chrome(
                options=options
            )

        else:
            service = self._build_service()

            driver = webdriver.Chrome(
                service=service,
                options=options,
            )

        driver.implicitly_wait(DEFAULT_TIMEOUT)
        driver.set_page_load_timeout(DEFAULT_TIMEOUT)

        return driver

    def start(self) -> None:
        """
        Start browser.
        """

        try:
            self._logger.info("Starting browser...")

            self._driver = self._create_driver()

            self._logger.success("Browser started successfully.")

        except Exception as error:
            self._logger.exception(error)

            raise BrowserInitializationError(
                "Failed to initialize browser."
            ) from error

    def get_driver(self) -> webdriver.Chrome:
        """
        Return active WebDriver.
        """

        if self._driver is None:
            raise BrowserInitializationError(
                "Browser has not been started."
            )

        return self._driver

    def close(self) -> None:
        """
        Close browser.
        """

        if self._driver is not None:
            self._logger.info("Closing browser...")

            self._driver.quit()

            self._driver = None

            self._logger.success("Browser closed.")