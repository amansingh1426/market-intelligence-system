"""Compare models on a chronological final holdout."""
from datetime import datetime
import json
import sys
from src.analysis.sentiment import SentimentAnalyzer
from src.models import Tweet
from train import train, predict


def compare(rows):
    rows = sorted(rows, key=lambda r: datetime.fromisoformat(r["timestamp"]))
    seen = set()
    for row in rows:
        key = " ".join(row["text"].casefold().split())
        if not key or key in seen or row["label"] not in (0, 1):
            raise ValueError("Expected unique nonempty binary-labeled texts")
        seen.add(key)
    if len(rows) < 10:
        raise ValueError("Need at least ten observations")
    a, b = len(rows) * 7 // 10, len(rows) * 8 // 10
    for cut in (a, b):
        if datetime.fromisoformat(rows[cut - 1]["timestamp"]) == datetime.fromisoformat(rows[cut]["timestamp"]):
            raise ValueError("Timestamp overlap at split")
    model = train(rows[:a])
    analyzer = SentimentAnalyzer()
    result = {}
    for name, split in [("validation", rows[a:b]), ("test", rows[b:])]:
        posts = [Tweet("sample", r["text"], datetime.fromisoformat(r["timestamp"])) for r in split]
        lexicon = [int(t.sentiment > 0) for t in analyzer.analyze(posts)]
        learned = [predict(model, r["text"]) for r in split]
        result[name] = {"n": len(split)}
        for method, guesses in [("lexicon", lexicon), ("naive_bayes", learned)]:
            result[name][method] = sum(g == r["label"] for g, r in zip(guesses, split)) / len(split)
    return result


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf8") as source:
        print(json.dumps(compare([json.loads(line) for line in source])))
