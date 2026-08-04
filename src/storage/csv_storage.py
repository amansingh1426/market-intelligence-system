"""
CSV storage for tweets.
"""

from __future__ import annotations

import csv
from pathlib import Path

from src.models import Tweet
from src.utils import get_logger


class CSVStorage:
    """
    Save tweets into a CSV file.
    """

    def __init__(self, output_dir: str = "data") -> None:

        self._logger = get_logger()
        self._output_dir = Path(output_dir)

        self._output_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

    def save(
        self,
        tweets: list[Tweet],
        filename: str = "tweets.csv",
    ) -> Path:

        output_file = self._output_dir / filename

        with output_file.open(
            "w",
            newline="",
            encoding="utf-8",
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "username",
                    "text",
                    "timestamp",
                    "likes",
                    "replies",
                    "reposts",
                    "views",
                    "hashtags",
                    "url",
                    "keyword",
                    "sentiment",
                ],
            )

            writer.writeheader()

            for tweet in tweets:
                writer.writerow(tweet.to_dict())

        self._logger.success(
            f"CSV saved to {output_file}"
        )

        return output_file