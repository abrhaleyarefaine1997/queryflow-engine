# a/gorithms/fd_discovery.py

from itertools import combinations
from typing import Dict, List, Tuple


Row = Dict[str, object]


def check_fd(rows: List[Row], lhs: Tuple[str, ...], rhs: str) -> bool:
    mapping = {}

    for row in rows:
        key = tuple(row[column] for column in lhs)
        value = row[rhs]

        if key in mapping:
            if mapping[key] != value:
                return False
        else:
            mapping[key] = value

    return True


def discover_fds(rows: List[Row]) -> List[Dict[str, object]]:
    if not rows:
        return []

    columns = tuple(rows[0].keys())
    discovered = []

    for size in range(1, len(columns)):
        for lhs in combinations(columns, size):
            for rhs in columns:
                if rhs in lhs:
                    continue

                if check_fd(rows, lhs, rhs):
                    discovered.append({
                        "lhs": lhs,
                        "rhs": rhs,
                    })

    return discovered

