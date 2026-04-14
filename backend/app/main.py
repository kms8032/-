from fastapi import FastAPI, HTTPException
from sqlalchemy import text

from app.db.session import engine
from app.api.endpoints.projects import router as projects_router
from app.api.endpoints.tasks import router as tasks_router

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Backend is running"}


@app.get("/db-test")
def db_test():
    """PostgreSQL 연결 테스트: SELECT 1 및 version() 확인."""
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1")).scalar_one()
            version = conn.execute(text("SELECT version()")).scalar_one()
        return {"status": "ok", "result": result, "version": version}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"DB connection failed: {e}")

# API 라우터
app.include_router(projects_router, prefix="/api")
app.include_router(tasks_router, prefix="/api")
