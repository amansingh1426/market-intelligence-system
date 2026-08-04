"""
Tweet data model.

Defines the structure used throughout the application to represent
a single tweet collected from X (Twitter).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True)
class Tweet:
    """
    Represents a single tweet.
    """

    username: str
    text: str
    timestamp: datetime

    likes: int = 0
    replies: int = 0
    reposts: int = 0
    views: int | None = None

    hashtags: list[str] = field(default_factory=list)

    url: str = ""

    keyword: str = ""
    sentiment: float | None = None

    def to_dict(self) -> dict:
        """
        Convert the Tweet object into a dictionary.
        """

        return {
            "username": self.username,
            "text": self.text,
            "timestamp": self.timestamp.isoformat(),
            "likes": self.likes,
            "replies": self.replies,
            "reposts": self.reposts,
            "views": self.views,
            "hashtags": self.hashtags,
            "url": self.url,
            "keyword": self.keyword,
            "sentiment": self.sentiment,
        }

    def __str__(self) -> str:
        """
        Human-readable representation.
        """

        return (
            f"Tweet("
            f"user='{self.username}', "
            f"likes={self.likes}, "
            f"reposts={self.reposts}"
            f")"
        )