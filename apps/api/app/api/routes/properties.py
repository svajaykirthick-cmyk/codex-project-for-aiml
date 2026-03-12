from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import and_, select
from sqlalchemy.orm import Session

from app.core.enums import PropertyStatus, Role
from app.core.security import get_current_user, require_role
from app.db.deps import get_db
from app.integrations.storage import create_presigned_put
from app.models import Application, Property
from app.schemas.api import PresignIn, PresignOut, PropertyIn

router = APIRouter(prefix="/properties", tags=["properties"])


@router.post("")
def create_property(payload: PropertyIn, current=Depends(require_role(Role.LANDLORD)), db: Session = Depends(get_db)):
    prop = Property(landlord_id=current["id"], **payload.model_dump())
    db.add(prop)
    db.commit()
    db.refresh(prop)
    return {"id": str(prop.id), "status": prop.status}


@router.patch("/{property_id}")
def update_property(property_id: str, payload: PropertyIn, current=Depends(require_role(Role.LANDLORD)), db: Session = Depends(get_db)):
    prop = db.get(Property, property_id)
    if not prop or str(prop.landlord_id) != current["id"]:
        raise HTTPException(status_code=404, detail="Property not found")
    for key, value in payload.model_dump().items():
        setattr(prop, key, value)
    db.commit()
    return {"message": "Property updated"}


@router.post("/{property_id}/publish")
def publish_property(property_id: str, current=Depends(require_role(Role.LANDLORD)), db: Session = Depends(get_db)):
    prop = db.get(Property, property_id)
    if not prop or str(prop.landlord_id) != current["id"]:
        raise HTTPException(status_code=404, detail="Property not found")
    prop.status = PropertyStatus.PUBLISHED
    db.commit()
    return {"message": "Published"}


@router.get("")
def list_properties(
    location: str | None = None,
    rent_min: float | None = None,
    rent_max: float | None = None,
    house_type: str | None = None,
    family_size: int | None = None,
    verified: bool | None = None,
    db: Session = Depends(get_db),
):
    stmt = select(Property).where(Property.status == PropertyStatus.PUBLISHED, Property.deleted_at.is_(None))
    if location:
        stmt = stmt.where(Property.address.ilike(f"%{location}%"))
    if rent_min is not None:
        stmt = stmt.where(Property.rent >= rent_min)
    if rent_max is not None:
        stmt = stmt.where(Property.rent <= rent_max)
    if house_type:
        stmt = stmt.where(Property.house_type == house_type)
    if verified is not None:
        stmt = stmt.where(Property.is_verified == verified)
    if family_size is not None:
        stmt = stmt.where(Property.bedrooms >= 1 if family_size <= 2 else Property.bedrooms >= 2)
    return db.scalars(stmt.order_by(Property.created_at.desc())).all()


@router.get("/{property_id}")
def get_property(property_id: str, db: Session = Depends(get_db)):
    prop = db.get(Property, property_id)
    if not prop:
        raise HTTPException(status_code=404, detail="Property not found")
    return prop


@router.delete("/{property_id}")
def soft_delete_property(property_id: str, current=Depends(require_role(Role.LANDLORD)), db: Session = Depends(get_db)):
    from datetime import datetime, timezone

    prop = db.get(Property, property_id)
    if not prop or str(prop.landlord_id) != current["id"]:
        raise HTTPException(status_code=404, detail="Property not found")
    prop.deleted_at = datetime.now(timezone.utc)
    db.commit()
    return {"message": "Deleted"}


@router.post("/{property_id}/media/presign", response_model=PresignOut)
def presign_media_upload(property_id: str, payload: PresignIn, current=Depends(require_role(Role.LANDLORD)), db: Session = Depends(get_db)):
    allowed = {"image/jpeg", "image/png", "video/mp4"}
    if payload.content_type not in allowed:
        raise HTTPException(status_code=400, detail="Unsupported media type")
    prop = db.get(Property, property_id)
    if not prop or str(prop.landlord_id) != current["id"]:
        raise HTTPException(status_code=404, detail="Property not found")
    url, key = create_presigned_put(payload.file_name, payload.content_type, prefix="property-media")
    return PresignOut(upload_url=url, object_key=key)


@router.post("/{property_id}/applications")
def apply_property(property_id: str, current=Depends(require_role(Role.TENANT)), db: Session = Depends(get_db)):
    app = Application(tenant_id=current["id"], property_id=property_id)
    db.add(app)
    db.commit()
    return {"message": "Application submitted"}
