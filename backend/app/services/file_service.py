from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.file import File
from app.services.project_service import ProjectService


def detect_language(path: str) -> str:
    ext = path.rsplit(".", 1)[-1].lower() if "." in path else ""
    return {
        "py": "python",
        "js": "javascript",
        "ts": "typescript",
        "tsx": "typescript",
        "json": "json",
        "html": "html",
        "css": "css",
        "md": "markdown",
    }.get(ext, "plaintext")


class FileService:
    @staticmethod
    def list_for_project(db: Session, *, user_id: str, project_id: str) -> list[File]:
        ProjectService.get_for_user(db, user_id=user_id, project_id=project_id)
        stmt = select(File).where(File.project_id == project_id).order_by(File.path.asc())
        return list(db.execute(stmt).scalars().all())

    @staticmethod
    def get_for_user(db: Session, *, user_id: str, file_id: str) -> File:
        file = db.get(File, file_id)
        if not file:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="File not found")
        ProjectService.get_for_user(db, user_id=user_id, project_id=file.project_id)
        return file

    @staticmethod
    def create(db: Session, *, user_id: str, project_id: str, path: str, language: str | None = None) -> File:
        ProjectService.get_for_user(db, user_id=user_id, project_id=project_id)
        file = File(project_id=project_id, path=path, language=language or detect_language(path), content="")
        db.add(file)
        try:
            db.commit()
        except IntegrityError as e:
            db.rollback()
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="File already exists") from e
        db.refresh(file)
        return file

    @staticmethod
    def update_content(db: Session, *, user_id: str, file_id: str, content: str) -> File:
        file = FileService.get_for_user(db, user_id=user_id, file_id=file_id)
        file.content = content
        db.add(file)
        db.commit()
        db.refresh(file)
        return file

    @staticmethod
    def delete(db: Session, *, user_id: str, file_id: str) -> File:
        file = FileService.get_for_user(db, user_id=user_id, file_id=file_id)
        db.delete(file)
        db.commit()
        return file

    @staticmethod
    def rename(db: Session, *, user_id: str, file_id: str, new_path: str) -> File:
        file = FileService.get_for_user(db, user_id=user_id, file_id=file_id)
        file.path = new_path
        file.language = detect_language(new_path)
        db.add(file)
        try:
            db.commit()
        except IntegrityError as e:
            db.rollback()
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="A file already exists at that path") from e
        db.refresh(file)
        return file
