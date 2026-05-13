# file: algorithms/candidate_keys.py

from itertools import combinations
from typing import Dict, List, Tuple

Row = Dict[str, object]

def is_candidate_key(rows: List[Row], columns: Tuple[str, ...]) -> bool:
    seen = set()

    for row in rows:
        key = tuple(row[column] for column in columns)

        if key in seen:
            return False

        seen.add(key)

    return True


def find_candidate_keys(rows: List[Row]) -> List[Tuple[str, ...]]:
    if not rows:
        return []

    columns = tuple(rows[0].keys())
    candidate_keys = []

    for size in range(1, len(columns) + 1):
        for candidate in combinations(columns, size):

            if any(set(existing).issubset(candidate) for existing in candidate_keys):
                continue

            if is_candidate_key(rows, candidate):
                candidate_keys.append(candidate)

    return candidate_keys