from fastapi import APIRouter
from pydantic import BaseModel
from app.db import get_connection

router = APIRouter(prefix="/organizations", tags=["organizations"])


class OrganizationCreate(BaseModel):
    name: str
    comment: str | None = None


@router.post("")
def create_organization(data: OrganizationCreate):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO organizations (name, comment)
                VALUES (%s, %s)
                RETURNING id, name, comment
                """,
                (data.name, data.comment),
            )
            created = cur.fetchone()
        conn.commit()
        return created
    finally:
        conn.close()


@router.get("")
def list_organizations():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, name, comment
                FROM organizations
                ORDER BY id
                """
            )
            return cur.fetchall()
    finally:
        conn.close()