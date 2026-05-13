# sql/optimizer.py

from catalog.catalog import CATALOG

def estimate_scan_cost(row_count):
    return row_count

def estimate_filter_cost(row_count):
    return row_count * 0.5

def estimate_projection_cost(row_count):
    return row_count * 0.2

def estimate_cost(plan):

    table = plan["table"]

    metadata = CATALOG.get(table, {})

    row_count = metadata.get("row_count", 1000)

    cost = 0

    cost += estimate_scan_cost(row_count)

    if plan.get("where"):
        cost += estimate_filter_cost(row_count)

    if plan["columns"] != ["*"]:
        cost += estimate_projection_cost(row_count)

    if metadata.get("candidate_keys"):
        cost *= 0.9

    return max(cost, 1)

def choose_strategy(plan):

    table = plan["table"]

    metadata = CATALOG.get(table, {})

    row_count = metadata.get("row_count", 1000)

    if plan.get("where"):

        if row_count > 100:
            return "FILTER_SCAN"

        return "INDEX_SCAN"

    if plan["columns"] == ["*"]:
        return "FULL_SCAN"

    return "PROJECTION_SCAN"

def should_skip(plan):

    table = plan.get("table")

    metadata = CATALOG.get(table, {})

    row_count = metadata.get("row_count", 0)

    if plan.get("where") and row_count < 50:
        return True

    return False


def optimize_sql_plan(plan):

    optimized = dict(plan)

    if should_skip(optimized):

        return {
            **optimized,
            "skipped": True,
            "reason": "Pruned by SQL optimizer"
        }

    optimized["steps"] = [
        step
        for step in optimized["steps"]
        if step is not None
    ]

    optimized["strategy"] = choose_strategy(optimized)

    optimized["cost"] = estimate_cost(optimized)

    optimized["metadata_used"] = {
        "row_count": CATALOG.get(
            optimized["table"],
            {}
        ).get("row_count", 0),

        "candidate_keys": CATALOG.get(
            optimized["table"],
            {}
        ).get("candidate_keys", []),

        "inds": CATALOG.get(
            optimized["table"],
            {}
        ).get("inds", [])
    }

    return optimized