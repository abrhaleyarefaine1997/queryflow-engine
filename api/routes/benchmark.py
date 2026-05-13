from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
import time

from core.orchestrator import run_query

router = APIRouter()


class QueryRequest(BaseModel):
    query: str
    table: Optional[str] = None


@router.post("/benchmark")
def benchmark(req: QueryRequest):
    start = time.time()
    result = run_query(req.query, req.table)
    end = time.time()

    return {
        **result,
        "execution_time_ms": (end - start) * 1000
    }