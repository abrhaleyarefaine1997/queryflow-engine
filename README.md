````md
# QueryFlow Engine

QueryFlow Engine is a **hybrid query processing system** that simulates how a database engine works internally. It combines a SQL execution engine, a metadata reasoning engine, and a cost-based optimizer, all exposed through a FastAPI backend.

---

# Architecture

![QueryFlow Engine Architecture](assets/architecture.png)
![QueryFlow Engine Architecture](assets/architecture.png)
# Features

## SQL Engine
- SELECT queries
- WHERE filtering
- Column projection
- Hash + nested loop joins (core support)

## Metadata Engine
- Functional Dependency checks (FD)
- Uniqueness validation
- Duplicate detection
- Inclusion Dependency (IND)

## Optimizer
- Cost-based optimization
- Strategy selection (FULL_SCAN, FILTER_SCAN, INDEX_SCAN, HASH_JOIN)
- Metadata-aware pruning

## API Layer
- `/query` unified endpoint for SQL + metadata queries
- Auto-generated Swagger docs at `/docs`

# Run

```bash
pip install fastapi uvicorn
uvicorn api.app:app --reload
````

Open:

* [http://127.0.0.1:8000](http://127.0.0.1:8000)
* [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)


# API

## GET /

Returns system status of the QueryFlow Engine.

## POST /query

### Request

```json
{
  "query": "SELECT name, city FROM customers WHERE age > 30",
  "table": "customers"
}
```

### Response

```json
{
  "engine": "sql",
  "parsed": {},
  "plan": {},
  "result": []
}
```

# Example Queries

## Metadata Queries

```
check fd customer_id -> city
check unique customer_id
find duplicates customer_id
check ind orders.customer_id ⊆ customers.customer_id
```

## SQL Queries

```sql
SELECT * FROM orders;
SELECT name, city FROM customers WHERE age > 30;
```

# Design Goal

This project demonstrates a simplified database internals pipeline:

**Parse → Plan → Optimize → Execute**

Inspired by:

* PostgreSQL query engine design
* Relational algebra systems
* Cost-based optimizers

# Project Structure

```
api/        FastAPI routes
core/       orchestrator + planner + optimizer + executor
sql/        SQL engine
metadata/   dependency + validation logic
catalog/    schema metadata
engine/     cost models
storage/    datasets
```

# Future Work

* `/explain` query plan endpoint
* `/benchmark` execution metrics
* query caching layer
* logging system
* Docker deployment
* visual execution plan graph


# Author

**Abrhaley Arefaine Hailenchael**

MSc, Warsaw University of Technology
Machine Learning • Data Science • Data Engineering

Email: [abrhaleyarefaine1997@gmail.com](mailto:abrhaleyarefaine1997@gmail.com)
Portfolio: [https://abrhaleyarefaine1997.github.io](https://abrhaleyarefaine1997.github.io)

```
```
