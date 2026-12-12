from fastapi import FastAPI
from app.db import get_connection

app = FastAPI(title="hr_ext API")


@app.get("/health")
def health_check():
    conn = get_connection()
    conn.close()
    return {"status": "ok", "db": "connected"}