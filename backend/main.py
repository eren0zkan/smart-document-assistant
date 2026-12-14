import models

Base.metadata.create_all(bind=engine)

from fastapi import FastAPI
from database import engine, Base
from sqlalchemy import text

app = FastAPI(title="Smart Document Assistant API")


@app.get("/")
def read_root():
    return {"message": "Smart Document Assistant API çalışıyor"}


@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/db-test")
def test_db_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            value = result.scalar()
            return {"db_status": "connected", "result": value}
    except Exception as e:
        return {"db_status": "error", "error": str(e)}