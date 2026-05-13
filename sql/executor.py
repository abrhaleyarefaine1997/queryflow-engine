# sql/executor.py

from storage.data import customers, orders, products
from catalog.catalog import CATALOG


DATASETS = {
    "customers": customers,
    "orders": orders,
    "products": products
}


def execute_sql_plan(plan):

    op = plan["operation"]

    if op == "SELECT":
        return execute_select(plan)

    if op == "JOIN":
        return execute_join(plan)

    raise ValueError(f"Unknown operation: {op}")


def execute_select(plan):

    rows = DATASETS[plan["table"]]

    if plan.get("where"):
        rows = apply_where(rows, plan["where"])

    columns = plan["columns"]

    if columns == ["*"]:
        return rows

    return [
        {col: row[col] for col in columns}
        for row in rows
    ]


def apply_where(rows, where):

    column = where["column"]
    operator = where["operator"]
    value = where["value"]

    result = []

    for row in rows:

        cell = row[column]

        if operator == "=" and cell == value:
            result.append(row)

        elif operator == ">" and cell > value:
            result.append(row)

        elif operator == "<" and cell < value:
            result.append(row)

    return result


# ---------------- JOIN STRATEGY ----------------

def choose_join_strategy(left_table, right_table):

    left_meta = CATALOG.get(left_table, {})
    right_meta = CATALOG.get(right_table, {})

    left_rows = left_meta.get("row_count", 1000)
    right_rows = right_meta.get("row_count", 1000)

    left_inds = left_meta.get("inds", [])
    right_inds = right_meta.get("inds", [])

    # FK hint → strong signal for hash join
    for ind in left_inds:
        if ind["right_table"] == right_table:
            return {"strategy": "HASH_JOIN", "build_side": "right"}

    for ind in right_inds:
        if ind["right_table"] == left_table:
            return {"strategy": "HASH_JOIN", "build_side": "left"}

    # fallback heuristic
    if left_rows <= right_rows:
        return {"strategy": "HASH_JOIN", "build_side": "left"}

    return {"strategy": "HASH_JOIN", "build_side": "right"}


def execute_join(plan):

    left_rows = DATASETS[plan["left_table"]]
    right_rows = DATASETS[plan["right_table"]]

    left_col = plan["left_column"]
    right_col = plan["right_column"]

    decision = choose_join_strategy(
        plan["left_table"],
        plan["right_table"]
    )

    build_side = decision["build_side"]

    if build_side == "right":
        return hash_join(left_rows, right_rows, left_col, right_col)

    return hash_join(right_rows, left_rows, right_col, left_col)


# ---------------- HASH JOIN ----------------

def hash_join(left_rows, right_rows, left_column, right_column):

    hash_table = {}

    for row in right_rows:
        key = row[right_column]
        hash_table.setdefault(key, []).append(row)

    result = []

    for row in left_rows:
        matches = hash_table.get(row[left_column], [])

        for match in matches:
            result.append({**row, **match})

    return result


# ---------------- NESTED LOOP JOIN ----------------

def nested_loop_join(left_rows, right_rows, left_column, right_column):

    result = []

    for left in left_rows:
        for right in right_rows:
            if left[left_column] == right[right_column]:
                result.append({**left, **right})

    return result