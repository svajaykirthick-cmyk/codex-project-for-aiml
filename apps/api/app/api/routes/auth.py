from fastapi import APIRouter, Depends, HTTPException, Request
from jose import JWTError, jwt
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.jwt import create_access_token, create_refresh_token
from app.core.rate_limit import limiter
from app.db.deps import get_db
from app.integrations.whatsapp_provider import send_login_success_whatsapp
from app.models import User, UserSession
from app.schemas.api import OTPRequestIn, OTPVerifyIn, RefreshIn, TokenOut
from app.services.audit_service import record_audit
from app.services.otp_service import create_otp, verify_otp

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/otp/request")
@limiter.limit("5/minute")
def request_otp(payload: OTPRequestIn, request: Request, db: Session = Depends(get_db)):
    code = create_otp(db, payload.phone, payload.purpose)
    record_audit(db, action="OTP_REQUESTED", target_type="PHONE", target_id=payload.phone)
    return {"message": "OTP sent", "dev_otp": code}


@router.post("/otp/verify", response_model=TokenOut)
@limiter.limit("10/minute")
async def verify_otp_route(payload: OTPVerifyIn, request: Request, db: Session = Depends(get_db)):
    if not verify_otp(db, payload.phone, payload.otp):
        raise HTTPException(status_code=400, detail="Invalid OTP")

    user = db.scalar(select(User).where(User.phone == payload.phone))
    if not user:
        user = User(phone=payload.phone, role=payload.role, name=payload.name)
        db.add(user)
        db.commit()
        db.refresh(user)

    if user.is_blocked:
        raise HTTPException(status_code=403, detail="User is blocked")

    access = create_access_token(str(user.id), user.role.value)
    refresh = create_refresh_token(str(user.id))
    db.add(UserSession(user_id=user.id, refresh_token=refresh))
    db.commit()

    await send_login_success_whatsapp(user.phone)
    return TokenOut(access_token=access, refresh_token=refresh, role=user.role)


@router.post("/refresh", response_model=TokenOut)
def refresh(payload: RefreshIn, db: Session = Depends(get_db)):
    settings = get_settings()
    try:
        data = jwt.decode(payload.refresh_token, settings.jwt_refresh_secret, algorithms=["HS256"])
    except JWTError as exc:
        raise HTTPException(status_code=401, detail="Invalid refresh token") from exc

    user = db.get(User, data["sub"])
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return TokenOut(
        access_token=create_access_token(str(user.id), user.role.value),
        refresh_token=create_refresh_token(str(user.id)),
        role=user.role,
    )


@router.post("/logout")
def logout(payload: RefreshIn, db: Session = Depends(get_db)):
    session = db.scalar(select(UserSession).where(UserSession.refresh_token == payload.refresh_token))
    if session:
        db.delete(session)
        db.commit()
    return {"message": "Logged out"}
