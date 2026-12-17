# Verification

Run `python -m unittest discover -s tests`. Use `python evaluate.py posts.jsonl` for chronological 70/10/20 train, validation and held-out accuracy by method. Freeze choices before viewing final scores. Record the data hash and commit. Tests use synthetic examples only.

After training, run `docker build -t sentiment . && docker run -p 8501:8501 -v "$PWD/models:/app/models:ro" sentiment`. Demo capture pending — compare two public examples. Next, report macro F1 and class distribution.
