"""
Visualization utilities.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt

from src.models import Tweet


class ChartGenerator:
    """
    Generates charts for the analysis results.
    """

    def __init__(self, output_dir: str = "output") -> None:

        self._output = Path(output_dir)

        self._output.mkdir(
            parents=True,
            exist_ok=True,
        )

    def sentiment_chart(
        self,
        tweets: list[Tweet],
    ) -> Path:

        scores = [
            tweet.sentiment
            for tweet in tweets
            if tweet.sentiment is not None
        ]

        plt.figure(figsize=(8, 5))

        plt.hist(
            scores,
            bins=10,
        )

        plt.title("Tweet Sentiment Distribution")

        plt.xlabel("Sentiment")

        plt.ylabel("Number of Tweets")

        output = self._output / "sentiment_distribution.png"

        plt.savefig(output)

        plt.close()

        return output

    def keyword_chart(
        self,
        keywords: list[tuple[str, float]],
    ) -> Path:

        words = [
            k[0]
            for k in keywords[:10]
        ]

        scores = [
            k[1]
            for k in keywords[:10]
        ]

        plt.figure(figsize=(10, 5))

        plt.bar(
            words,
            scores,
        )

        plt.xticks(rotation=45)

        plt.title("Top TF-IDF Keywords")

        output = self._output / "keywords.png"

        plt.tight_layout()

        plt.savefig(output)

        plt.close()

        return output