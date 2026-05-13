# file: algorithms/stats.py

from collections import Counter


def distinct_count(rows, column):
    return len({row[column] for row in rows})


def null_count(rows, column):
    return sum(1 for row in rows if row.get(column) is None)


def null_ratio(rows, column):
    if not rows:
        return 0
    return null_count(rows, column) / len(rows)


def frequency_distribution(rows, column):
    values = [row[column] for row in rows]
    return dict(Counter(values))


def uniqueness_ratio(rows, column):
    if not rows:
        return 0
    return distinct_count(rows, column) / len(rows)


def column_summary(rows, column):
    return {
        "column": column,
        "row_count": len(rows),
        "distinct_count": distinct_count(rows, column),
        "null_count": null_count(rows, column),
        "null_ratio": null_ratio(rows, column),
        "uniqueness_ratio": uniqueness_ratio(rows, column),
        "frequency_distribution": frequency_distribution(rows, column)
    }