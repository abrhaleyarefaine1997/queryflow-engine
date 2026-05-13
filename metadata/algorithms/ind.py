# file: algorithms/ind.py

def check_ind(left_rows, right_rows, left_column, right_column):
    right_values = {row[right_column] for row in right_rows}

    for row in left_rows:
        if row[left_column] not in right_values:
            return False

    return True