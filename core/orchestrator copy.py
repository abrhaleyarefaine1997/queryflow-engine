# core/orchestrator.py

from core.parser import parse_query
from core.planner import create_plan
from core.optimizer import optimize
from core.executor import execute

from sql.parser import parse_sql
from sql.planner import create_sql_plan
from sql.optimizer import optimize_sql_plan
from sql.executor import execute_sql_plan

from catalog.catalog import CATALOG

def should_skip_metadata_plan(plan):
    operation = plan["operation"]

    if operation in (
        "CHECK_FD",
        "CHECK_UNIQUE",
        "FIND_DUPLICATES"
    ):
        table = plan.get("table")

        if not table:
            return False

        metadata = CATALOG.get(table, {})

        if metadata.get("candidate_keys"):
            return True

    return False


def should_skip_sql_plan(plan):
    table = plan.get("table")

    metadata = CATALOG.get(table, {})

    row_count = metadata.get("row_count", 0)

    if plan.get("where") and row_count < 50:
        return True

    return False


def run_query(query: str, table: str = None):
    query = query.strip()

    if query.upper().startswith("SELECT"):
        return run_sql_query(query)

    return run_metadata_query(query, table)


def run_metadata_query(query: str, table: str):
    parsed = parse_query(query)

    plan = create_plan(parsed)

    if table:
        plan["table"] = table

    if should_skip_metadata_plan(plan):
        return {
            "type": "METADATA",
            "skipped": True,
            "reason": "Pruned by metadata rules",
            "parsed": parsed,
        }

    optimized_plan = optimize(plan)

    result = execute(optimized_plan, table)

    return {
        "type": "METADATA",
        "parsed": parsed,
        "plan": optimized_plan,
        "result": result,
    }


def run_sql_query(query: str):
    parsed = parse_sql(query)

    plan = create_sql_plan(parsed)

    if should_skip_sql_plan(plan):
        return {
            "type": "SQL",
            "skipped": True,
            "reason": "Pruned by SQL rules",
            "parsed": parsed,
        }

    optimized_plan = optimize_sql_plan(plan)

    result = execute_sql_plan(optimized_plan)

    return {
        "type": "SQL",
        "parsed": parsed,
        "plan": optimized_plan,
        "result": result,
    }