import psycopg2
from fastapi import APIRouter
from ems_backend_python.db.database import cursor

router = APIRouter()


@router.get("/health")
def health() -> dict[str, bool]:
    return {"up": True}


@router.get("/health/db")
def health_db() -> dict[str, str]:
    try:
        cursor.execute("SELECT 1")
        return {"database": "connected"}
    except psycopg2.Error:
        return {"database": "not connected"}
