# file: metadata/validator.py

from typing import Dict, List


class SchemaValidator:

    def validate_columns(
        self,
        rows: List[Dict[str, object]],
        required_columns: List[str]
    ) -> None:

        if not rows:
            raise ValueError("Empty dataset")

        available_columns = set(rows[0].keys())

        missing_columns = [
            column
            for column in required_columns
            if column not in available_columns
        ]

        if missing_columns:
            raise ValueError(
                f"Missing columns: {missing_columns}"
            )