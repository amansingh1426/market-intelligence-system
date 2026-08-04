from datetime import datetime

from src.models import Tweet


def main():
    tweet = Tweet(
        username="OpenAI",
        text="Market sentiment is improving.",
        timestamp=datetime.now(),
        likes=150,
        replies=12,
        reposts=30,
        views=2500,
        hashtags=["AI", "Markets"],
        url="https://x.com/example",
        keyword="AI",
    )

    print(tweet)
    print()
    print(tweet.to_dict())


if __name__ == "__main__":
    main()