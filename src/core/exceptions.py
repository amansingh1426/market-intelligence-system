"""
Custom exceptions for the Market Intelligence System.

Each exception represents a failure in a specific layer of the
application, making debugging and logging much clearer.
"""


class MarketIntelligenceError(Exception):
    """
    Base exception for the entire application.
    """

    pass


class BrowserInitializationError(MarketIntelligenceError):
    """
    Raised when the Selenium browser cannot be initialized.
    """

    pass


class BrowserClosedError(MarketIntelligenceError):
    """
    Raised when attempting to use a browser that has already been closed.
    """

    pass


class ScrapingError(MarketIntelligenceError):
    """
    Raised when scraping fails.
    """

    pass


class DataProcessingError(MarketIntelligenceError):
    """
    Raised when preprocessing fails.
    """

    pass


class StorageError(MarketIntelligenceError):
    """
    Raised when data cannot be stored.
    """

    pass


class AnalysisError(MarketIntelligenceError):
    """
    Raised during feature engineering or signal generation.
    """

    pass