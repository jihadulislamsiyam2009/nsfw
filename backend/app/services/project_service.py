from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.project import Project


class ProjectService:
    @staticmethod
    def list_for_user(db: Session, user_id: str) -> list[Project]:
        stmt = select(Project).where(Project.user_id == user_id).order_by(Project.created_at.desc())
        return list(db.execute(stmt).scalars().all())

    @staticmethod
    def get_for_user(db: Session, *, user_id: str, project_id: str) -> Project:
        project = db.get(Project, project_id)
        if not project or project.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
        return project

    @staticmethod
    def create(db: Session, *, user_id: str, name: str, description: str | None, language: str) -> Project:
        project = Project(user_id=user_id, name=name, description=description, language=language)
        db.add(project)
        db.commit()
        db.refresh(project)
        return project

    @staticmethod
    def update(db: Session, *, user_id: str, project_id: str, data: dict) -> Project:
        project = ProjectService.get_for_user(db, user_id=user_id, project_id=project_id)
        for key in ("name", "description", "language"):
            if key in data and data[key] is not None:
                setattr(project, key, data[key])
        db.add(project)
        db.commit()
        db.refresh(project)
        return project

    @staticmethod
    def delete(db: Session, *, user_id: str, project_id: str) -> None:
        project = ProjectService.get_for_user(db, user_id=user_id, project_id=project_id)
        db.delete(project)
        db.commit()
