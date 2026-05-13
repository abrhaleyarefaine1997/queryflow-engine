from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

from core.orchestrator import run_query

router = APIRouter()


class QueryRequest(BaseModel):
    query: str
    table: Optional[str] = None


@router.post("/query")
def query(req: QueryRequest):
    return run_query(req.query, req.table)