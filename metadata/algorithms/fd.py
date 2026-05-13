# file: algorithms/fd.py

def check_fd(rows, lhs, rhs):
    mapping = {}

    for row in rows:
        key = tuple(row[col] for col in lhs)
        value = row[rhs]

        if key in mapping and mapping[key] != value:
            return False

        mapping[key] = value

    return True