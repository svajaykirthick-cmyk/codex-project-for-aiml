from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.enums import PropertyStatus, Role
from app.core.security import require_role
from app.db.deps import get_db
from app.models import Property, User, VerificationLog

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/users")
def list_users(current=Depends(require_role(Role.ADMIN)), db: Session = Depends(get_db)):
    return db.scalars(select(User).order_by(User.created_at.desc())).all()


@router.patch("/users/{user_id}/block")
def block_user(user_id: str, payload: dict, current=Depends(require_role(Role.ADMIN)), db: Session = Depends(get_db)):
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.is_blocked = payload.get("is_blocked", True)
    db.commit()
    return {"message": "User updated"}


@router.get("/properties")
def list_properties(current=Depends(require_role(Role.ADMIN)), db: Session = Depends(get_db)):
    return db.scalars(select(Property).order_by(Property.created_at.desc())).all()


@router.patch("/properties/{property_id}/moderate")
def moderate_property(property_id: str, payload: dict, current=Depends(require_role(Role.ADMIN)), db: Session = Depends(get_db)):
    prop = db.get(Property, property_id)
    if not prop:
        raise HTTPException(status_code=404, detail="Property not found")
    if payload.get("action") == "remove":
        prop.status = PropertyStatus.REMOVED
        prop.deleted_at = datetime.now(timezone.utc)
    if payload.get("action") == "verify":
        prop.is_verified = True
    db.commit()
    return {"message": "Moderated"}


@router.get("/verification-logs")
def verification_logs(current=Depends(require_role(Role.ADMIN)), db: Session = Depends(get_db)):
    return db.scalars(select(VerificationLog).order_by(VerificationLog.created_at.desc())).all()
