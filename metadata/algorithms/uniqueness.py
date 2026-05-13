# file: algorithms/uniqueness.py

def check_unique(rows, column):
    seen = set()

    for row in rows:
        value = row[column]

        if value in seen:
            return False

        seen.add(value)

    return True