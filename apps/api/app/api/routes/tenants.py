from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.enums import Role
from app.core.security import require_role
from app.db.deps import get_db
from app.models import TenantProfile
from app.schemas.api import TenantProfileIn

router = APIRouter(prefix="/tenants", tags=["tenants"])


@router.post("/profile")
def create_tenant_profile(payload: TenantProfileIn, current=Depends(require_role(Role.TENANT)), db: Session = Depends(get_db)):
    profile = db.scalar(select(TenantProfile).where(TenantProfile.user_id == current["id"]))
    if profile:
        return {"message": "Profile already exists"}
    profile = TenantProfile(user_id=current["id"], **payload.model_dump())
    db.add(profile)
    db.commit()
    return {"message": "Tenant profile created"}


@router.get("/profile")
def get_tenant_profile(current=Depends(require_role(Role.TENANT)), db: Session = Depends(get_db)):
    profile = db.scalar(select(TenantProfile).where(TenantProfile.user_id == current["id"]))
    return profile


@router.patch("/profile")
def update_tenant_profile(payload: TenantProfileIn, current=Depends(require_role(Role.TENANT)), db: Session = Depends(get_db)):
    profile = db.scalar(select(TenantProfile).where(TenantProfile.user_id == current["id"]))
    if not profile:
        profile = TenantProfile(user_id=current["id"], **payload.model_dump())
        db.add(profile)
    else:
        for key, value in payload.model_dump().items():
            setattr(profile, key, value)
    db.commit()
    return {"message": "Tenant profile updated"}
