"""
Market Intelligence System
Entry point of the application.
"""

from __future__ import annotations

from datetime import datetime

from src.models import Tweet
from src.pipeline import MarketPipeline


def load_demo_data() -> list[Tweet]:
    """
    Generate sample tweets for demonstration.
    """

    return [

        Tweet(
            username="elonmusk",
            text="Tesla reports amazing profits and strong AI growth.",
            timestamp=datetime.now(),
            keyword="Tesla",
        ),

        Tweet(
            username="nvidia",
            text="NVIDIA continues record AI chip growth.",
            timestamp=datetime.now(),
            keyword="NVIDIA",
        ),

        Tweet(
            username="marketwatch",
            text="Markets fall after weak earnings and terrible outlook.",
            timestamp=datetime.now(),
            keyword="Market",
        ),

        Tweet(
            username="investor",
            text="Microsoft delivers excellent quarterly results.",
            timestamp=datetime.now(),
            keyword="Microsoft",
        ),

    ]


def print_report(result: dict) -> None:
    """
    Display the final report.
    """

    print("\n")
    print("=" * 70)
    print("          MARKET INTELLIGENCE REPORT")
    print("=" * 70)

    print(f"\nTweets Processed      : {len(result['tweets'])}")
    print(f"Trading Signal        : {result['signal']}")
    print(f"Average Sentiment     : {result['average_sentiment']}")

    print("\nTop Keywords")
    print("-" * 70)

    for word, score in result["keywords"][:10]:

        print(f"{word:<20} {score:.3f}")

    print("\nGenerated Files")
    print("-" * 70)

    print(f"CSV File             : {result['csv_path']}")
    print(f"Parquet File         : {result['parquet_path']}")
    print(f"Sentiment Chart      : {result['sentiment_chart']}")
    print(f"Keyword Chart        : {result['keyword_chart']}")

    print("\n")
    print("=" * 70)
    print("Pipeline executed successfully.")
    print("=" * 70)


def main():

    print("\nStarting Market Intelligence System...\n")

    tweets = load_demo_data()

    pipeline = MarketPipeline()

    result = pipeline.run(tweets)

    print_report(result)


if __name__ == "__main__":
    main()