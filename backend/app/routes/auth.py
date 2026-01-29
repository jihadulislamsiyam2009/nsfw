from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.schemas.auth import AuthTokens, LoginRequest, RefreshRequest
from app.schemas.user import UserCreate, UserOut
from app.services.auth_service import AuthService
from app.services.user_service import UserService

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserOut)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    user = UserService.create_user(db, email=payload.email, password=payload.password)
    return user


@router.post("/login", response_model=AuthTokens)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    access, refresh, exp = AuthService.login(db, email=payload.email, password=payload.password)
    return AuthTokens(access_token=access, refresh_token=refresh, expires_in=exp)


@router.post("/refresh", response_model=AuthTokens)
def refresh(payload: RefreshRequest, db: Session = Depends(get_db)):
    access, refresh_token, exp = AuthService.refresh(db, refresh_token=payload.refresh_token)
    return AuthTokens(access_token=access, refresh_token=refresh_token, expires_in=exp)


@router.post("/logout")
def logout():
    return {"ok": True}


@router.get("/me", response_model=UserOut)
def me(user=Depends(get_current_user)):
    return user
