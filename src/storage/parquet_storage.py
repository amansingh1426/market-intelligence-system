"""
Parquet storage for tweets.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.models import Tweet
from src.utils import get_logger


class ParquetStorage:
    """
    Save tweets into a Parquet file.
    """

    def __init__(self, output_dir: str = "data") -> None:

        self._logger = get_logger()
        self._output_dir = Path(output_dir)

        self._output_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

    def save(
        self,
        tweets: list[Tweet],
        filename: str = "tweets.parquet",
    ) -> Path:

        output_file = self._output_dir / filename

        df = pd.DataFrame(
            [tweet.to_dict() for tweet in tweets]
        )

        df.to_parquet(
            output_file,
            index=False,
        )

        self._logger.success(
            f"Parquet saved to {output_file}"
        )

        return output_file