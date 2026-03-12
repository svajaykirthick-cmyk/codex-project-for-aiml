from sqlalchemy.orm import Session
from app.models import AuditLog


def record_audit(db: Session, action: str, actor_id: str | None = None, target_type: str = "SYSTEM", target_id: str | None = None) -> None:
    db.add(AuditLog(actor_id=actor_id, action=action, target_type=target_type, target_id=target_id))
    db.commit()
