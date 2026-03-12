from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.deps import get_db
from app.models import User
from app.schemas.api import UserOut, UserUpdateIn

router = APIRouter(tags=["users"])


@router.get("/me", response_model=UserOut)
def get_me(current=Depends(get_current_user), db: Session = Depends(get_db)):
    user = db.get(User, current["id"])
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return UserOut(id=str(user.id), name=user.name, phone=user.phone, role=user.role)


@router.patch("/me", response_model=UserOut)
def update_me(payload: UserUpdateIn, current=Depends(get_current_user), db: Session = Depends(get_db)):
    user = db.get(User, current["id"])
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if payload.name is not None:
        user.name = payload.name
    db.commit()
    db.refresh(user)
    return UserOut(id=str(user.id), name=user.name, phone=user.phone, role=user.role)
