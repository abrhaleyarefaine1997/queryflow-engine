# file: metadata/executor.py

from storage.data import customers, orders, products

from metadata.algorithms.fd import check_fd
from metadata.algorithms.uniqueness import check_unique
from metadata.algorithms.duplicates import find_duplicates
from metadata.algorithms.ind import check_ind

from metadata.validator import SchemaValidator


DATASETS = {
    "customers": customers,
    "orders": orders,
    "products": products
}


validator = SchemaValidator()


def execute_metadata_plan(plan, table_name=None):

    operation = plan["operation"]

    if operation == "CHECK_FD":
        return execute_fd(plan, table_name)

    if operation == "CHECK_UNIQUE":
        return execute_unique(plan, table_name)

    if operation == "FIND_DUPLICATES":
        return execute_duplicates(plan, table_name)

    if operation == "CHECK_IND":
        return execute_ind(plan)

    raise ValueError(f"Unknown metadata operation: {operation}")


def get_rows(table_name):

    if table_name not in DATASETS:
        raise ValueError(f"Unknown table: {table_name}")

    return DATASETS[table_name]


def execute_fd(plan, table_name):

    rows = get_rows(table_name)

    validator.validate_columns(
        rows,
        plan["lhs"] + [plan["rhs"]]
    )

    return check_fd(
        rows,
        plan["lhs"],
        plan["rhs"]
    )


def execute_unique(plan, table_name):

    rows = get_rows(table_name)

    validator.validate_columns(
        rows,
        [plan["column"]]
    )

    return check_unique(
        rows,
        plan["column"]
    )


def execute_duplicates(plan, table_name):

    rows = get_rows(table_name)

    validator.validate_columns(
        rows,
        [plan["column"]]
    )

    return find_duplicates(
        rows,
        plan["column"]
    )


def execute_ind(plan):

    left_rows = get_rows(plan["left_table"])
    right_rows = get_rows(plan["right_table"])

    validator.validate_columns(
        left_rows,
        [plan["left_column"]]
    )

    validator.validate_columns(
        right_rows,
        [plan["right_column"]]
    )

    return check_ind(
        left_rows,
        right_rows,
        plan["left_column"],
        plan["right_column"]
    )