"""
CRUD operations for File model
"""
from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import and_
from ..database.models.file import File, FileType, FileStatus
from ..database.schemas.file import FileCreate, FileUpdate


class FileCRUD:
    def get(self, db: Session, id: str) -> Optional[File]:
        return db.query(File).filter(File.id == id).first()

    def get_by_user(
        self, db: Session, user_id: str, skip: int = 0, limit: int = 100
    ) -> List[File]:
        return (
            db.query(File)
            .filter(File.user_id == user_id)
            .order_by(File.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_type(
        self, db: Session, user_id: str, file_type: FileType, skip: int = 0, limit: int = 100
    ) -> List[File]:
        return (
            db.query(File)
            .filter(and_(File.user_id == user_id, File.file_type == file_type))
            .order_by(File.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_processed_files(
        self, db: Session, user_id: str, skip: int = 0, limit: int = 100
    ) -> List[File]:
        return (
            db.query(File)
            .filter(and_(File.user_id == user_id, File.is_processed == True))
            .order_by(File.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_multi(
        self, db: Session, skip: int = 0, limit: int = 100
    ) -> List[File]:
        return db.query(File).offset(skip).limit(limit).all()

    def create(self, db: Session, obj_in: FileCreate, user_id: str) -> File:
        db_obj = File(
            user_id=user_id,
            **obj_in.model_dump()
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(
        self, db: Session, db_obj: File, obj_in: FileUpdate
    ) -> File:
        update_data = obj_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def delete(self, db: Session, id: str) -> Optional[File]:
        obj = self.get(db, id)
        if obj:
            db.delete(obj)
            db.commit()
        return obj

    def update_status(
        self, db: Session, file_id: str, status: FileStatus
    ) -> Optional[File]:
        file = self.get(db, file_id)
        if file:
            file.status = status
            db.add(file)
            db.commit()
            db.refresh(file)
            return file
        return None

    def mark_as_processed(
        self, db: Session, file_id: str, processed_file_id: str
    ) -> Optional[File]:
        file = self.get(db, file_id)
        if file:
            file.is_processed = True
            file.processed_file_id = processed_file_id
            db.add(file)
            db.commit()
            db.refresh(file)
            return file
        return None


file_crud = FileCRUD()
