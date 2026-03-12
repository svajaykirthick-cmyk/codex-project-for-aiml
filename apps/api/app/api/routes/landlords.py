from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.enums import Role, VerificationStatus
from app.core.security import require_role
from app.db.deps import get_db
from app.integrations.pan_provider import verify_pan
from app.models import LandlordProfile, VerificationLog

router = APIRouter(prefix="/landlords", tags=["landlords"])


@router.post("/pan/verify")
async def pan_verify(payload: dict, current=Depends(require_role(Role.LANDLORD)), db: Session = Depends(get_db)):
    pan_number = payload.get("pan_number", "")
    response = await verify_pan(pan_number)

    profile = db.scalar(select(LandlordProfile).where(LandlordProfile.user_id == current["id"]))
    if not profile:
        profile = LandlordProfile(user_id=current["id"], pan_number=pan_number)
        db.add(profile)

    profile.pan_number = pan_number
    profile.verification_status = VerificationStatus.VERIFIED if response.get("status") == "VERIFIED" else VerificationStatus.REJECTED
    db.add(VerificationLog(user_id=current["id"], event_type="PAN_VERIFICATION", status=profile.verification_status.value))
    db.commit()

    return {"status": profile.verification_status, "provider": response}


@router.get("/verification/status")
def verification_status(current=Depends(require_role(Role.LANDLORD)), db: Session = Depends(get_db)):
    profile = db.scalar(select(LandlordProfile).where(LandlordProfile.user_id == current["id"]))
    return {"status": profile.verification_status if profile else VerificationStatus.PENDING}


@router.get("/properties")
def my_properties(current=Depends(require_role(Role.LANDLORD)), db: Session = Depends(get_db)):
    from app.models import Property

    return db.scalars(select(Property).where(Property.landlord_id == current["id"]).order_by(Property.created_at.desc())).all()


@router.get("/applications")
def landlord_applications(current=Depends(require_role(Role.LANDLORD)), db: Session = Depends(get_db)):
    from app.models import Application, Property

    landlord_property_ids = db.scalars(select(Property.id).where(Property.landlord_id == current["id"])).all()
    return db.scalars(select(Application).where(Application.property_id.in_(landlord_property_ids))).all()
