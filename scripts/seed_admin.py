import uuid
from datetime import datetime, timezone

from app.db.session import SessionLocal
from app.models import User
from app.core.enums import Role


def seed_admin(phone: str = "+911111111111", name: str = "Platform Admin") -> None:
    db = SessionLocal()
    try:
        exists = db.query(User).filter(User.phone == phone).first()
        if exists:
            return
        db.add(
            User(
                id=uuid.uuid4(),
                name=name,
                phone=phone,
                role=Role.ADMIN,
                is_blocked=False,
                created_at=datetime.now(timezone.utc),
                updated_at=datetime.now(timezone.utc),
            )
        )
        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    seed_admin()
