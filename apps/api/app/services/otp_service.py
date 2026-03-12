from datetime import datetime, timedelta, timezone
import random

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models import OTPCode


def create_otp(db: Session, phone: str, purpose: str) -> str:
    code = str(random.randint(100000, 999999))
    settings = get_settings()
    expires_at = datetime.now(timezone.utc) + timedelta(seconds=settings.otp_ttl_seconds)
    db.add(OTPCode(phone=phone, purpose=purpose, code=code, expires_at=expires_at))
    db.commit()
    return code


def verify_otp(db: Session, phone: str, code: str) -> bool:
    stmt = (
        select(OTPCode)
        .where(OTPCode.phone == phone, OTPCode.code == code)
        .order_by(OTPCode.expires_at.desc())
    )
    otp = db.scalar(stmt)
    if not otp:
        return False
    return otp.expires_at >= datetime.now(timezone.utc)
