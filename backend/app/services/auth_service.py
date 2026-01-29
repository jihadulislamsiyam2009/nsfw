from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    verify_password,
)
from app.models.user import User
from app.services.user_service import UserService


class AuthService:
    @staticmethod
    def login(db: Session, *, email: str, password: str) -> tuple[str, str, int]:
        user = UserService.get_by_email(db, email)
        if not user or not verify_password(password, user.password_hash):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

        access, access_exp = create_access_token(user.id)
        refresh, _ = create_refresh_token(user.id)
        return access, refresh, access_exp

    @staticmethod
    def refresh(db: Session, *, refresh_token: str) -> tuple[str, str, int]:
        payload = decode_token(refresh_token)
        if payload.get("type") != "refresh":
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")

        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")

        user = db.get(User, user_id)
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")

        access, access_exp = create_access_token(user.id)
        refresh, _ = create_refresh_token(user.id)
        return access, refresh, access_exp
