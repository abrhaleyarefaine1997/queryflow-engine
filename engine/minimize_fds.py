#engine/minimize_fds.py
from typing import Dict, List

def minimize_fds(fds: List[Dict[str, object]]) -> List[Dict[str, object]]:
    fds = sorted(fds, key=lambda x: len(x["lhs"]))
    minimal = []

    for fd in fds:
        lhs = set(fd["lhs"])
        rhs = fd["rhs"]

        redundant = False

        for kept in minimal:
            if kept["rhs"] != rhs:
                continue

            if set(kept["lhs"]).issubset(lhs):
                redundant = True
                break

        if not redundant:
            minimal.append(fd)

    return minimal