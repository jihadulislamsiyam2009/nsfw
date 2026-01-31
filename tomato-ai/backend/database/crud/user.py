"""
CRUD operations for User model
"""
from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import or_
from ..database.models.user import User, UserRole, SubscriptionTier
from ..database.schemas.user import UserCreate, UserUpdate
from ..utils.password import hash_password


class UserCRUD:
    def get(self, db: Session, id: str) -> Optional[User]:
        return db.query(User).filter(User.id == id).first()

    def get_by_email(self, db: Session, email: str) -> Optional[User]:
        return db.query(User).filter(User.email == email).first()

    def get_by_google_id(self, db: Session, google_id: str) -> Optional[User]:
        return db.query(User).filter(User.google_id == google_id).first()

    def get_by_github_id(self, db: Session, github_id: str) -> Optional[User]:
        return db.query(User).filter(User.github_id == github_id).first()

    def get_multi(
        self, db: Session, skip: int = 0, limit: int = 100
    ) -> List[User]:
        return db.query(User).offset(skip).limit(limit).all()

    def search(self, db: Session, query: str, skip: int = 0, limit: int = 100) -> List[User]:
        search_pattern = f"%{query}%"
        return db.query(User).filter(
            or_(
                User.email.ilike(search_pattern),
                User.full_name.ilike(search_pattern)
            )
        ).offset(skip).limit(limit).all()

    def create(self, db: Session, obj_in: UserCreate) -> User:
        db_obj = User(
            email=obj_in.email,
            password=hash_password(obj_in.password),
            full_name=obj_in.full_name,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def create_oauth(self, db: Session, email: str, provider: str, provider_id: str, full_name: Optional[str] = None) -> User:
        db_obj = User(
            email=email,
            full_name=full_name,
            is_verified=True,
            is_active=True
        )
        
        if provider == "google":
            db_obj.google_id = provider_id
        elif provider == "github":
            db_obj.github_id = provider_id
        
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(
        self, db: Session, db_obj: User, obj_in: UserUpdate
    ) -> User:
        update_data = obj_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def delete(self, db: Session, id: str) -> Optional[User]:
        obj = self.get(db, id)
        if obj:
            db.delete(obj)
            db.commit()
        return obj

    def update_credits(self, db: Session, user_id: str, amount: int) -> Optional[User]:
        user = self.get(db, user_id)
        if user:
            user.credits_remaining += amount
            db.add(user)
            db.commit()
            db.refresh(user)
            return user
        return None

    def update_subscription(
        self, db: Session, user_id: str, tier: SubscriptionTier
    ) -> Optional[User]:
        user = self.get(db, user_id)
        if user:
            user.subscription_tier = tier
            db.add(user)
            db.commit()
            db.refresh(user)
            return user
        return None

    def update_storage_usage(self, db: Session, user_id: str, amount: int) -> Optional[User]:
        user = self.get(db, user_id)
        if user:
            user.storage_used += amount
            db.add(user)
            db.commit()
            db.refresh(user)
            return user
        return None

    def update_last_login(self, db: Session, user_id: str) -> Optional[User]:
        user = self.get(db, user_id)
        if user:
            from datetime import datetime
            user.last_login = datetime.utcnow()
            db.add(user)
            db.commit()
            db.refresh(user)
            return user
        return None


user_crud = UserCRUD()
