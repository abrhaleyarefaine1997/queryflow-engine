#api/app.py
from fastapi import FastAPI
from api.routes.query import router as query_router
from api.routes.explain import router as explain_router
from api.routes.benchmark import router as benchmark_router

app = FastAPI(title="QueryFlow Engine API")

app.include_router(query_router)
app.include_router(explain_router)
app.include_router(benchmark_router)


@app.get("/")
def home():
    return {
        "status": "running",
        "engine": "QueryFlow Engine"
    }