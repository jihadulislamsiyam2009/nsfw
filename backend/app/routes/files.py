from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.schemas.file import FileCreate, FileOut, FileRenameRequest, FileUpdate
from app.services.file_service import FileService
from app.services.ws_manager import ws_manager

router = APIRouter(tags=["files"])


@router.get("/projects/{project_id}/files", response_model=list[FileOut])
def list_files(project_id: str, user=Depends(get_current_user), db: Session = Depends(get_db)):
    files = FileService.list_for_project(db, user_id=user.id, project_id=project_id)
    return [
        FileOut(
            id=f.id,
            project_id=f.project_id,
            path=f.path,
            content=None,
            language=f.language,
            created_at=f.created_at,
            updated_at=f.updated_at,
        )
        for f in files
    ]


@router.get("/files/{file_id}", response_model=FileOut)
def get_file(file_id: str, user=Depends(get_current_user), db: Session = Depends(get_db)):
    f = FileService.get_for_user(db, user_id=user.id, file_id=file_id)
    return FileOut(
        id=f.id,
        project_id=f.project_id,
        path=f.path,
        content=f.content,
        language=f.language,
        created_at=f.created_at,
        updated_at=f.updated_at,
    )


@router.post("/projects/{project_id}/files", response_model=FileOut)
def create_file(project_id: str, payload: FileCreate, user=Depends(get_current_user), db: Session = Depends(get_db)):
    f = FileService.create(db, user_id=user.id, project_id=project_id, path=payload.path, language=payload.language)
    try:
        from anyio import from_thread

        from_thread.run(
            ws_manager.broadcast,
            project_id,
            {"type": "file_created", "projectId": project_id, "fileId": f.id, "path": f.path},
        )
    except Exception:
        pass

    return FileOut(
        id=f.id,
        project_id=f.project_id,
        path=f.path,
        content=f.content,
        language=f.language,
        created_at=f.created_at,
        updated_at=f.updated_at,
    )


@router.put("/files/{file_id}", response_model=FileOut)
def update_file(file_id: str, payload: FileUpdate, user=Depends(get_current_user), db: Session = Depends(get_db)):
    f = FileService.update_content(db, user_id=user.id, file_id=file_id, content=payload.content)
    try:
        from anyio import from_thread

        from_thread.run(
            ws_manager.broadcast,
            f.project_id,
            {"type": "file_updated", "projectId": f.project_id, "fileId": f.id, "path": f.path},
        )
    except Exception:
        pass

    return FileOut(
        id=f.id,
        project_id=f.project_id,
        path=f.path,
        content=f.content,
        language=f.language,
        created_at=f.created_at,
        updated_at=f.updated_at,
    )


@router.delete("/files/{file_id}")
def delete_file(file_id: str, user=Depends(get_current_user), db: Session = Depends(get_db)):
    file = FileService.delete(db, user_id=user.id, file_id=file_id)
    try:
        from anyio import from_thread

        from_thread.run(
            ws_manager.broadcast,
            file.project_id,
            {"type": "file_deleted", "projectId": file.project_id, "fileId": file.id, "path": file.path},
        )
    except Exception:
        pass
    return {"ok": True}


@router.post("/files/{file_id}/rename", response_model=FileOut)
def rename_file(file_id: str, payload: FileRenameRequest, user=Depends(get_current_user), db: Session = Depends(get_db)):
    f = FileService.rename(db, user_id=user.id, file_id=file_id, new_path=payload.new_path)
    return FileOut(
        id=f.id,
        project_id=f.project_id,
        path=f.path,
        content=f.content,
        language=f.language,
        created_at=f.created_at,
        updated_at=f.updated_at,
    )


@router.post("/files/{file_id}/move", response_model=FileOut)
def move_file(file_id: str, payload: FileRenameRequest, user=Depends(get_current_user), db: Session = Depends(get_db)):
    f = FileService.rename(db, user_id=user.id, file_id=file_id, new_path=payload.new_path)
    return FileOut(
        id=f.id,
        project_id=f.project_id,
        path=f.path,
        content=f.content,
        language=f.language,
        created_at=f.created_at,
        updated_at=f.updated_at,
    )
