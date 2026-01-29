from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.schemas.project import ProjectCreate, ProjectOut, ProjectUpdate
from app.services.project_service import ProjectService

router = APIRouter(prefix="/projects", tags=["projects"])


@router.get("", response_model=list[ProjectOut])
def list_projects(user=Depends(get_current_user), db: Session = Depends(get_db)):
    return ProjectService.list_for_user(db, user_id=user.id)


@router.post("", response_model=ProjectOut)
def create_project(payload: ProjectCreate, user=Depends(get_current_user), db: Session = Depends(get_db)):
    return ProjectService.create(
        db, user_id=user.id, name=payload.name, description=payload.description, language=payload.language
    )


@router.get("/{project_id}", response_model=ProjectOut)
def get_project(project_id: str, user=Depends(get_current_user), db: Session = Depends(get_db)):
    return ProjectService.get_for_user(db, user_id=user.id, project_id=project_id)


@router.put("/{project_id}", response_model=ProjectOut)
def update_project(project_id: str, payload: ProjectUpdate, user=Depends(get_current_user), db: Session = Depends(get_db)):
    data = payload.model_dump(exclude_unset=True)
    return ProjectService.update(db, user_id=user.id, project_id=project_id, data=data)


@router.delete("/{project_id}")
def delete_project(project_id: str, user=Depends(get_current_user), db: Session = Depends(get_db)):
    ProjectService.delete(db, user_id=user.id, project_id=project_id)
    return {"ok": True}
