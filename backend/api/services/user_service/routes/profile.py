"""
API Routes - User Profile
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...database.session import get_db
from ...database.schemas.user import UserResponse, UserUpdate
from ...database.crud.user import user_crud
from .auth import get_current_user

router = APIRouter(prefix="/me", tags=["profile"])


@router.get("/", response_model=UserResponse)
async def get_me(
    current_user = Depends(get_current_user)
):
    return UserResponse.model_validate(current_user)


@router.put("/", response_model=UserResponse)
async def update_me(
    user_update: UserUpdate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user = user_crud.update(db, db_obj=current_user, obj_in=user_update)
    return UserResponse.model_validate(user)
