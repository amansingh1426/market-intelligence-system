"""
TF-IDF keyword extraction.
"""

from __future__ import annotations



from src.models import Tweet


class KeywordExtractor:
    """
    Extract important keywords using TF-IDF.
    """

    def extract(
        self,
        tweets: list[Tweet],
        top_k: int = 20,
    ) -> list[tuple[str, float]]:

        if not tweets:
            return []

        corpus = [
            tweet.text
            for tweet in tweets
            if tweet.text.strip()
        ]

        if not corpus:
            return []

        from sklearn.feature_extraction.text import TfidfVectorizer
        vectorizer = TfidfVectorizer(
            stop_words="english",
            max_features=100,
        )

        matrix = vectorizer.fit_transform(corpus)

        scores = matrix.sum(axis=0).A1

        words = vectorizer.get_feature_names_out()

        keywords = sorted(
            zip(words, scores),
            key=lambda x: x[1],
            reverse=True,
        )

        return keywords[:top_k]