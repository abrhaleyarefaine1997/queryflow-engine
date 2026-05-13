# file: algorithms/duplicates.py

def find_duplicates(rows, column):
    seen = set()
    duplicates = set()

    for row in rows:
        value = row[column]

        if value in seen:
            duplicates.add(value)
        else:
            seen.add(value)

    return sorted(list(duplicates))