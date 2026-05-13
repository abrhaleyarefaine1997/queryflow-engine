# file: metadata/profiler.py

from typing import Dict, List, Any

from metadata.algorithms.candidate_keys import find_candidate_keys
from metadata.algorithms.fd_discovery import discover_fds
from metadata.algorithms.stats import column_summary
from engine.minimize_fds import minimize_fds


def profile_dataset(rows: List[Dict[str, Any]]) -> Dict[str, Any]:

    if not rows:
        return {}

    columns = list(rows[0].keys())

    column_profiles = [
        column_summary(rows, column)
        for column in columns
    ]

    raw_fds = discover_fds(rows)

    minimized_fds = minimize_fds(raw_fds)

    candidate_keys = find_candidate_keys(rows)

    return {
        "row_count": len(rows),
        "column_count": len(columns),
        "columns": columns,
        "column_profiles": column_profiles,
        "functional_dependencies": minimized_fds,
        "candidate_keys": candidate_keys
    }