"""
Core package.
"""

from .browser import BrowserManager
from .exceptions import (
    MarketIntelligenceError,
    BrowserInitializationError,
    BrowserClosedError,
    ScrapingError,
    DataProcessingError,
    StorageError,
    AnalysisError,
)

__all__ = [
    "BrowserManager",
    "MarketIntelligenceError",
    "BrowserInitializationError",
    "BrowserClosedError",
    "ScrapingError",
    "DataProcessingError",
    "StorageError",
    "AnalysisError",
]