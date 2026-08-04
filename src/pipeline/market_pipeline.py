"""
Market Intelligence Pipeline.
"""

from __future__ import annotations

from src.analysis import (
    KeywordExtractor,
    SentimentAnalyzer,
    SignalGenerator,
)

from src.models import Tweet
from src.preprocessing import TweetCleaner
from src.storage import (
    CSVStorage,
    ParquetStorage,
)

from src.visualization import ChartGenerator
from src.utils import get_logger


class MarketPipeline:
    """
    Runs the complete processing pipeline.
    """

    def __init__(self) -> None:

        self._logger = get_logger()

        self._cleaner = TweetCleaner()

        self._csv = CSVStorage()

        self._parquet = ParquetStorage()

        self._keywords = KeywordExtractor()

        self._sentiment = SentimentAnalyzer()

        self._signal = SignalGenerator()

        self._charts = ChartGenerator()

    def run(
        self,
        tweets: list[Tweet],
    ) -> dict:
        """
        Execute the complete pipeline.
        """

        self._logger.info(
            "Starting processing pipeline..."
        )

        # 1. Clean tweets
        tweets = self._cleaner.clean(
            tweets
        )

        # 2. Save cleaned tweets
        csv_path = self._csv.save(
            tweets
        )

        parquet_path = self._parquet.save(
            tweets
        )

        # 3. Extract keywords
        keywords = self._keywords.extract(
            tweets
        )

        # 4. Sentiment analysis
        tweets = self._sentiment.analyze(
            tweets
        )

        # 5. Generate trading signal
        signal, score = self._signal.generate(
            tweets
        )

        # 6. Generate charts
        sentiment_chart = self._charts.sentiment_chart(
            tweets
        )

        keyword_chart = self._charts.keyword_chart(
            keywords
        )

        self._logger.success(
            "Pipeline completed."
        )

        return {
            "tweets": tweets,
            "keywords": keywords,
            "signal": signal,
            "average_sentiment": score,
            "csv_path": csv_path,
            "parquet_path": parquet_path,
            "sentiment_chart": sentiment_chart,
            "keyword_chart": keyword_chart,
        }