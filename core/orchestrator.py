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


def run_query(query: str, table: str = None):
    query = query.strip()

    if query.upper().startswith("SELECT"):
        return run_sql_pipeline(query)

    return run_metadata_pipeline(query, table)


def run_metadata_pipeline(query, table):

    parsed = parse_query(query)
    plan = create_plan(parsed)

    optimized = optimize(plan)
    result = execute(optimized, table)

    return {
        "engine": "metadata",
        "parsed": parsed,
        "plan": optimized,
        "result": result
    }

def run_sql_pipeline(query):

    parsed = parse_sql(query)
    plan = create_sql_plan(parsed)

    optimized = optimize_sql_plan(plan)
    result = execute_sql_plan(optimized)

    return {
        "engine": "sql",
        "parsed": parsed,
        "plan": optimized,
        "result": result
    }