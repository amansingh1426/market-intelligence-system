"""
Simple rule-based sentiment analysis.
"""

from __future__ import annotations

from src.models import Tweet


class SentimentAnalyzer:
    """
    Simple lexicon-based sentiment analyzer.
    """

    POSITIVE_WORDS = {
        "good", "great", "excellent", "amazing", "awesome",
        "profit", "profits", "growth", "bullish", "buy",
        "strong", "positive", "gain", "gains", "up",
        "success", "surge", "record"
    }

    NEGATIVE_WORDS = {
        "bad", "poor", "terrible", "loss", "losses",
        "bearish", "sell", "weak", "negative", "drop",
        "crash", "fall", "falls", "decline", "down",
        "fail", "failure", "risk"
    }

    def analyze(
        self,
        tweets: list[Tweet],
    ) -> list[Tweet]:

        for tweet in tweets:

            words = tweet.text.lower().split()

            positive = sum(
                1 for word in words
                if word in self.POSITIVE_WORDS
            )

            negative = sum(
                1 for word in words
                if word in self.NEGATIVE_WORDS
            )

            total = positive + negative

            if total == 0:
                score = 0.0
            else:
                score = (positive - negative) / total

            tweet.sentiment = round(score, 3)

        return tweets