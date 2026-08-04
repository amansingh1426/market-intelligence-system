"""
Abstract base class for all scrapers.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from src.models import Tweet


class BaseScraper(ABC):
    """
    Defines the interface for every scraper implementation.
    """

    @abstractmethod
    def start(self) -> None:
        """
        Initialize scraper resources.
        """
        raise NotImplementedError

    @abstractmethod
    def scrape(self, keyword: str) -> list[Tweet]:
        """
        Scrape data for a given keyword.

        Parameters
        ----------
        keyword : str
            Search keyword.

        Returns
        -------
        list[Tweet]
        """
        raise NotImplementedError

    @abstractmethod
    def stop(self) -> None:
        """
        Release scraper resources.
        """
        raise NotImplementedError