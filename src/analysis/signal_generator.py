"""
Trading signal generation.
"""

from __future__ import annotations

from src.models import Tweet


class SignalGenerator:
    """
    Generate BUY / HOLD / SELL signal
    from tweet sentiments.
    """

    BUY_THRESHOLD = 0.20
    SELL_THRESHOLD = -0.20

    def generate(
        self,
        tweets: list[Tweet],
    ) -> tuple[str, float]:
        """
        Generate trading signal.

        Returns:
            (signal, average_sentiment)
        """

        if not tweets:
            return ("HOLD", 0.0)

        sentiments = [
            tweet.sentiment
            for tweet in tweets
            if tweet.sentiment is not None
        ]

        if not sentiments:
            return ("HOLD", 0.0)

        average = sum(sentiments) / len(sentiments)

        if average >= self.BUY_THRESHOLD:
            signal = "BUY"

        elif average <= self.SELL_THRESHOLD:
            signal = "SELL"

        else:
            signal = "HOLD"

        return signal, round(average, 3)