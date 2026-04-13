from fastapi import FastAPI, HTTPException
from sqlalchemy import text

from app.db.session import engine

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Backend is running"}


@app.get("/db-test")
def db_test():
    """Simple DB connectivity check using PostgreSQL.

    Executes `SELECT 1` and returns the PostgreSQL version on success.
    """
    try:
        with engine.connect() as conn:
            # Basic connectivity probe
            result = conn.execute(text("SELECT 1")).scalar_one()
            version = conn.execute(text("SELECT version()")).scalar_one()
        return {"status": "ok", "result": result, "version": version}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"DB connection failed: {e}")
