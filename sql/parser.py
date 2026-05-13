import re

def parse_sql(query: str):

    query = query.strip()

    pattern = re.compile(
        r"SELECT\s+(?P<columns>.+?)\s+"
        r"FROM\s+(?P<table>\w+)"
        r"(?:\s+WHERE\s+(?P<where>.+))?",
        re.IGNORECASE,
    )

    match = pattern.match(query)

    if not match:
        raise ValueError("Invalid SQL query")

    columns_raw = match.group("columns")
    table = match.group("table")
    where_raw = match.group("where")

    columns = [
        col.strip()
        for col in columns_raw.split(",")
    ]

    parsed = {
        "type": "SELECT",
        "table": table,
        "columns": columns,
        "where": None,
    }

    if where_raw:

        where_match = re.match(
            r"(\w+)\s*(=|>|<|>=|<=|!=)\s*(.+)",
            where_raw.strip(),
        )

        if not where_match:
            raise ValueError("Invalid WHERE clause")

        column = where_match.group(1)
        operator = where_match.group(2)
        value = where_match.group(3).strip()

        if value.isdigit():
            value = int(value)
        else:
            value = value.strip("\"'")

        parsed["where"] = {
            "column": column,
            "operator": operator,
            "value": value,
        }

    return parsed