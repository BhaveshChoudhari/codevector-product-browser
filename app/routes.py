from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database import SessionLocal

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/products")
def get_products(
    limit: int = 20,
    category: str = None,
    cursor_created_at: str = None,
    cursor_id: int = None,
    db: Session = Depends(get_db)
):

    query = """
    SELECT *
    FROM products
    WHERE 1=1
    """

    params = {}

    if category:
        query += " AND category = :category "
        params["category"] = category

    if cursor_created_at and cursor_id:
        query += """
        AND (created_at,id)
        <
        (:cursor_created_at,:cursor_id)
        """

        params["cursor_created_at"] = cursor_created_at
        params["cursor_id"] = cursor_id

    query += """
    ORDER BY created_at DESC,id DESC
    LIMIT :limit
    """

    params["limit"] = limit

    rows = db.execute(
        text(query),
        params
    ).mappings().all()

    next_cursor = None

    if rows:
        last = rows[-1]

        next_cursor = {
            "cursor_created_at": str(last["created_at"]),
            "cursor_id": last["id"]
        }

    return {
        "count": len(rows),
        "products": [dict(row) for row in rows],
        "next_cursor": next_cursor
    }