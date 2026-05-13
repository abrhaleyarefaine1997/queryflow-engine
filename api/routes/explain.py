from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

from core.orchestrator import run_query

router = APIRouter()


class QueryRequest(BaseModel):
    query: str
    table: Optional[str] = None


@router.post("/explain")
def explain(req: QueryRequest):
    result = run_query(req.query, req.table)

    return {
        "engine": result.get("engine"),
        "parsed": result.get("parsed"),
        "plan": result.get("plan")
    }