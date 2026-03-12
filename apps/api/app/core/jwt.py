from datetime import datetime, timedelta, timezone
from jose import jwt

from app.core.config import get_settings


def create_access_token(subject: str, role: str) -> str:
    settings = get_settings()
    exp = datetime.now(tz=timezone.utc) + timedelta(minutes=settings.jwt_access_expire_minutes)
    return jwt.encode({"sub": subject, "role": role, "exp": exp}, settings.jwt_secret, algorithm="HS256")


def create_refresh_token(subject: str) -> str:
    settings = get_settings()
    exp = datetime.now(tz=timezone.utc) + timedelta(days=settings.jwt_refresh_expire_days)
    return jwt.encode({"sub": subject, "exp": exp}, settings.jwt_refresh_secret, algorithm="HS256")
