# engine/cost_model.py

def scan_cost(rows: int) -> float:
    return rows


def filter_cost(rows: int) -> float:
    return rows * 0.5


def projection_cost(rows: int) -> float:
    return rows * 0.2


def hash_join_cost(left_rows: int, right_rows: int) -> float:
    return left_rows + right_rows


def nested_loop_join_cost(left_rows: int, right_rows: int) -> float:
    return left_rows * right_rows