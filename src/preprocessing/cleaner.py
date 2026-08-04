"""
Tweet cleaning utilities.
"""

from __future__ import annotations

import re

from src.models import Tweet


class TweetCleaner:
    """
    Clean tweet text before analysis.
    """

    URL_PATTERN = re.compile(r"https?://\S+")
    MENTION_PATTERN = re.compile(r"@\w+")
    HASHTAG_PATTERN = re.compile(r"#(\w+)")
    SPACE_PATTERN = re.compile(r"\s+")

    def clean(self, tweets: list[Tweet]) -> list[Tweet]:
        """
        Clean all tweets.
        """

        cleaned: list[Tweet] = []

        for tweet in tweets:

            text = tweet.text

            # Extract hashtags before removing them
            hashtags = self.HASHTAG_PATTERN.findall(text)

            # Clean tweet text
            text = self.URL_PATTERN.sub("", text)
            text = self.MENTION_PATTERN.sub("", text)
            text = self.HASHTAG_PATTERN.sub("", text)
            text = self.SPACE_PATTERN.sub(" ", text)

            # Update tweet
            tweet.text = text.strip()
            tweet.hashtags = hashtags

            # Skip empty tweets after cleaning
            if tweet.text:
                cleaned.append(tweet)

        return cleaned