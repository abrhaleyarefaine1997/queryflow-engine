# core/optimizer.py

from catalog.catalog import CATALOG


def estimate_row_count(plan):
    table = plan.get("table")

    if table:
        return CATALOG.get(table, {}).get("row_count", 1000)

    return plan.get("rows", 1000)


def cost_scan(rows):
    return rows

def cost_sort(rows):
    return rows * 2

def cost_subset(rows):
    return rows * 2

def choose_fd_strategy(rows):

    if cost_scan(rows) <= cost_sort(rows):
        return "HASH_MAP", cost_scan(rows)

    return "SORT_SCAN", cost_sort(rows)

def choose_unique_strategy(rows):

    if rows < 1000:
        return "SET", cost_scan(rows)

    return "SORT_UNIQUE", cost_sort(rows)


def choose_duplicate_strategy(rows):

    if rows < 1000:
        return "SET", cost_scan(rows)

    return "SORT_GROUP", cost_sort(rows)


def choose_ind_strategy(rows):
    return "SET_SUBSET", cost_subset(rows)


def should_skip(plan):

    operation = plan.get("operation")
    table = plan.get("table")

    if not table:
        return False

    metadata = CATALOG.get(table, {})

    # Candidate keys already guarantee uniqueness
    if operation in (
        "CHECK_FD",
        "CHECK_UNIQUE",
        "FIND_DUPLICATES"
    ):

        if metadata.get("candidate_keys"):
            return True

    return False


def _build_plan(plan, strategy_fn):

    # Skip expensive execution if metadata already proves answer
    if should_skip(plan):

        return {
            **plan,
            "skipped": True,
            "reason": "Pruned by optimizer rules"
        }

    rows = estimate_row_count(plan)

    strategy, cost = strategy_fn(rows)

    return {
        **plan,
        "strategy": strategy,
        "cost": cost
    }


def optimize_fd(plan):
    return _build_plan(plan, choose_fd_strategy)


def optimize_unique(plan):
    return _build_plan(plan, choose_unique_strategy)


def optimize_duplicate(plan):
    return _build_plan(plan, choose_duplicate_strategy)


def optimize_ind(plan):
    return _build_plan(plan, choose_ind_strategy)


# -----------------------------------
# OPTIMIZER REGISTRY
# -----------------------------------

OPT_RULES = {
    "CHECK_FD": optimize_fd,
    "CHECK_UNIQUE": optimize_unique,
    "FIND_DUPLICATES": optimize_duplicate,
    "CHECK_IND": optimize_ind
}

def optimize(plan):

    operation = plan.get("operation")

    if operation not in OPT_RULES:
        raise ValueError(f"Unknown operation: {operation}")

    return OPT_RULES[operation](plan)