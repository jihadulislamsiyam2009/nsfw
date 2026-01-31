"""
API Routes - User Authentication
"""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from typing import Optional
from datetime import datetime
from ...database.session import get_db
from ...database.schemas.user import (
    UserCreate,
    UserUpdate,
    UserResponse,
    UserLogin,
    Token,
    PasswordChange,
    OAuthCallback,
)
from ...database.crud.user import user_crud
from ...utils.password import hash_password, verify_password
from ...utils.jwt import create_tokens, verify_token
from ...utils.cache import cache_client

router = APIRouter(prefix="/auth", tags=["authentication"])


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    existing_user = user_crud.get_by_email(db, email=user_data.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    user = user_crud.create(db, obj_in=user_data)
    return user


@router.post("/login", response_model=Token)
async def login(
    credentials: UserLogin,
    db: Session = Depends(get_db)
):
    user = user_crud.get_by_email(db, email=credentials.email)
    
    if not user or not verify_password(credentials.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is inactive"
        )
    
    user_crud.update_last_login(db, user.id)
    
    access_token, refresh_token = create_tokens(str(user.id), user.email)
    
    return Token(
        access_token=access_token,
        refresh_token=refresh_token,
        user=UserResponse.model_validate(user)
    )


@router.post("/token", response_model=Token)
async def login_oauth2(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = user_crud.get_by_email(db, email=form_data.username)
    
    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    
    access_token, refresh_token = create_tokens(str(user.id), user.email)
    
    return Token(
        access_token=access_token,
        refresh_token=refresh_token,
        user=UserResponse.model_validate(user)
    )


@router.post("/refresh", response_model=Token)
async def refresh_token(refresh_token: str, db: Session = Depends(get_db)):
    token_data = verify_token(refresh_token, token_type="refresh")
    
    if not token_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )
    
    user = user_crud.get_by_email(db, email=token_data["email"])
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    access_token, new_refresh_token = create_tokens(str(user.id), user.email)
    
    return Token(
        access_token=access_token,
        refresh_token=new_refresh_token,
        user=UserResponse.model_validate(user)
    )


@router.post("/oauth/google", response_model=Token)
async def google_oauth(callback: OAuthCallback, db: Session = Depends(get_db)):
    from authlib.integrations.base_client import OAuthError
    
    try:
        google = OAuth2Session(settings.GOOGLE_CLIENT_ID, redirect_uri=settings.GOOGLE_REDIRECT_URI)
        token = google.fetch_token(
            'https://oauth2.googleapis.com/token',
            client_secret=settings.GOOGLE_CLIENT_SECRET,
            code=callback.code
        )
        
        resp = google.get('https://www.googleapis.com/oauth2/v2/userinfo')
        user_info = resp.json()
        
        user = user_crud.get_by_google_id(db, google_id=str(user_info['id']))
        
        if not user:
            user = user_crud.create_oauth(
                db,
                email=user_info['email'],
                provider="google",
                provider_id=str(user_info['id']),
                full_name=user_info.get('name')
            )
        
        access_token, refresh_token = create_tokens(str(user.id), user.email)
        
        return Token(
            access_token=access_token,
            refresh_token=refresh_token,
            user=UserResponse.model_validate(user)
        )
    
    except OAuthError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"OAuth error: {e}"
        )


@router.post("/oauth/github", response_model=Token)
async def github_oauth(callback: OAuthCallback, db: Session = Depends(get_db)):
    from authlib.integrations.base_client import OAuthError
    
    try:
        github = OAuth2Session(settings.GITHUB_CLIENT_ID, redirect_uri=settings.GITHUB_REDIRECT_URI)
        token = github.fetch_token(
            'https://github.com/login/oauth/access_token',
            client_secret=settings.GITHUB_CLIENT_SECRET,
            code=callback.code
        )
        
        resp = github.get('https://api.github.com/user')
        user_info = resp.json()
        
        user = user_crud.get_by_github_id(db, github_id=str(user_info['id']))
        
        if not user:
            user = user_crud.create_oauth(
                db,
                email=user_info['email'],
                provider="github",
                provider_id=str(user_info['id']),
                full_name=user_info.get('name') or user_info.get('login')
            )
        
        access_token, refresh_token = create_tokens(str(user.id), user.email)
        
        return Token(
            access_token=access_token,
            refresh_token=refresh_token,
            user=UserResponse.model_validate(user)
        )
    
    except OAuthError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"OAuth error: {e}"
        )
