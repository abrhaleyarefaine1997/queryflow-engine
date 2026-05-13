from storage.data import customers, orders, products
from metadata.algorithms.fd import check_fd
from metadata.algorithms.uniqueness import check_unique
from metadata.algorithms.duplicates import find_duplicates
from metadata.algorithms.ind import check_ind

DATASETS = {
    "customers": customers,
    "orders": orders,
    "products": products
}


def execute(plan, table_name=None):
    op = plan["operation"]

    if op == "CHECK_FD":
        return execute_fd(plan, table_name)

    if op == "CHECK_UNIQUE":
        return execute_unique(plan, table_name)

    if op == "FIND_DUPLICATES":
        return execute_duplicates(plan, table_name)

    if op == "CHECK_IND":
        return execute_ind(plan)

    raise ValueError(f"Unknown operation: {op}")


def _get_table(table_name):
    if table_name not in DATASETS:
        raise ValueError(f"Unknown table: {table_name}")
    return DATASETS[table_name]


def execute_fd(plan, table_name):
    rows = _get_table(table_name)
    return check_fd(rows, plan["lhs"], plan["rhs"])


def execute_unique(plan, table_name):
    rows = _get_table(table_name)
    return check_unique(rows, plan["column"])


def execute_duplicates(plan, table_name):
    rows = _get_table(table_name)
    return find_duplicates(rows, plan["column"])


def execute_ind(plan):
    left_rows = _get_table(plan["left_table"])
    right_rows = _get_table(plan["right_table"])

    return check_ind(
        left_rows,
        right_rows,
        plan["left_column"],
        plan["right_column"]
    )