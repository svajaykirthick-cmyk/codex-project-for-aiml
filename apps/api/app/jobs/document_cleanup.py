from datetime import datetime, timezone

from sqlalchemy import delete

from app.db.session import SessionLocal
from app.models import Document


def delete_expired_documents() -> int:
    db = SessionLocal()
    try:
        stmt = delete(Document).where(Document.delete_after <= datetime.now(timezone.utc))
        result = db.execute(stmt)
        db.commit()
        return result.rowcount or 0
    finally:
        db.close()
