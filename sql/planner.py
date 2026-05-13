def create_sql_plan(parsed_query):

    if parsed_query["type"] != "SELECT":
        raise ValueError("Unsupported SQL query type")

    steps = ["SCAN_TABLE"]

    if parsed_query.get("where"):
        steps.append("FILTER_ROWS")

    steps.append("PROJECT_COLUMNS")

    return {
        "operation": "SELECT",
        "table": parsed_query["table"],
        "columns": parsed_query["columns"],
        "where": parsed_query["where"],
        "steps": steps,
    }