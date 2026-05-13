# core/planner.py

from sql.planner import create_sql_plan


def create_fd_plan(parsed):
    return {
        "operation": "CHECK_FD",
        "lhs": parsed["lhs"],
        "rhs": parsed["rhs"],
    }


def create_unique_plan(parsed):
    return {
        "operation": "CHECK_UNIQUE",
        "column": parsed["column"],
    }


def create_duplicate_plan(parsed):
    return {
        "operation": "FIND_DUPLICATES",
        "column": parsed["column"],
    }


def create_ind_plan(parsed):
    return {
        "operation": "CHECK_IND",
        "left_table": parsed["left_table"],
        "left_column": parsed["left_column"],
        "right_table": parsed["right_table"],
        "right_column": parsed["right_column"],
    }


def create_plan(parsed):

    t = parsed["type"]

    if t == "SELECT":
        return create_sql_plan(parsed)

    if t == "FD":
        return create_fd_plan(parsed)

    if t == "UNIQUE":
        return create_unique_plan(parsed)

    if t == "DUPLICATE":
        return create_duplicate_plan(parsed)

    if t == "IND":
        return create_ind_plan(parsed)

    raise ValueError(f"Unknown type: {t}")