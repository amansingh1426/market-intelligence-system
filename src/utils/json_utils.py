"""
Utility functions for reading and writing JSON files.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def save_json(data: Any, file_path: Path) -> None:
    """
    Save data to a JSON file.
    """

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with file_path.open(
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False,
        )


def load_json(file_path: Path) -> Any:
    """
    Load data from a JSON file.
    """

    with file_path.open(
        "r",
        encoding="utf-8",
    ) as file:

        return json.load(file)