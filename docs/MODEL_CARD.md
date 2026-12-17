# Binary financial sentiment

The baseline estimates word likelihoods with add-one smoothing. Counts are deterministic. Label negative posts 0 and positive posts 1. Exclude neutral posts. Unseen words receive no weight and ties count as negative. English word lists and this classifier can miss sarcasm and context.

Supply permitted JSONL rows with text, timestamp (ISO 8601 UTC) and label. Remove near duplicates and related reposts before splitting. Use only the training window with `python train.py train.jsonl models/sentiment.json`. The demo reads that JSON file. No proprietary data, pretrained artifacts or market performance claims are included.
