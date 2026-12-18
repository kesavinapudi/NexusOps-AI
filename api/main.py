from pydantic import BaseModel, Field
import sqlite3
from pathlib import Path
from contextlib import closing
from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="NexusOps AI API",
    description="Retail and Supply Chain Intelligence API",
    version="1.0.0"
)

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "nexusops.db"


@app.get("/")
def home():
    return {
        "message": "Welcome to NexusOps AI API"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "NexusOps AI"
    }


@app.get("/sales/summary")
def sales_summary():
    try:
        with closing(sqlite3.connect(
            DB_PATH.as_uri() + "?mode=ro",
            uri=True
        )) as conn:
            conn.row_factory = sqlite3.Row

            result = conn.execute("""
                SELECT
                    COALESCE(SUM(total_units), 0) AS total_units_sold,
                    COUNT(DISTINCT item_id) AS total_products,
                    COUNT(DISTINCT store_id) AS total_stores,
                    COUNT(DISTINCT state_id) AS total_states,
                    COUNT(DISTINCT cat_id) AS total_categories
                FROM sales_summary
            """).fetchone()

            return dict(result)

    except sqlite3.Error:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )
@app.get("/sales/stores")
def sales_by_store():
    try:
        with closing(sqlite3.connect(
            DB_PATH.as_uri() + "?mode=ro",
            uri=True
        )) as conn:
            conn.row_factory = sqlite3.Row

            results = conn.execute("""
                SELECT
                    store_id,
                    state_id,
                    SUM(total_units) AS total_units_sold
                FROM sales_summary
                GROUP BY store_id, state_id
                ORDER BY total_units_sold DESC
            """).fetchall()

            return [dict(row) for row in results]

    except sqlite3.Error:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )
    from pydantic import BaseModel, Field
from urllib.error import URLError


class AgentRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)


@app.post("/ai/ask")
def ask_agent(request: AgentRequest):
    from api.ai_agent import run_agent

    try:
        return run_agent(request.question)
    except (URLError, TimeoutError):
        raise HTTPException(
            status_code=503,
            detail="Local AI service unavailable"
        )
    


    