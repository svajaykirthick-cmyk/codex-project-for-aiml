from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.enums import Role
from app.core.security import require_role
from app.db.deps import get_db
from app.models import Favorite

router = APIRouter(prefix="/favorites", tags=["favorites"])


@router.post("/{property_id}")
def add_favorite(property_id: str, current=Depends(require_role(Role.TENANT)), db: Session = Depends(get_db)):
    fav = db.scalar(select(Favorite).where(Favorite.user_id == current["id"], Favorite.property_id == property_id))
    if fav:
        return {"message": "Already saved"}
    db.add(Favorite(user_id=current["id"], property_id=property_id))
    db.commit()
    return {"message": "Saved"}


@router.delete("/{property_id}")
def remove_favorite(property_id: str, current=Depends(require_role(Role.TENANT)), db: Session = Depends(get_db)):
    fav = db.scalar(select(Favorite).where(Favorite.user_id == current["id"], Favorite.property_id == property_id))
    if fav:
        db.delete(fav)
        db.commit()
    return {"message": "Removed"}


@router.get("")
def list_favorites(current=Depends(require_role(Role.TENANT)), db: Session = Depends(get_db)):
    return db.scalars(select(Favorite).where(Favorite.user_id == current["id"])).all()
