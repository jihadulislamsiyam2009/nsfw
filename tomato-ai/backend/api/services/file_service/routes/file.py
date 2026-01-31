"""
API Routes - Files
"""
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, status
from sqlalchemy.orm import Session
from typing import List
from ...database.session import get_db
from ...database.schemas.file import FileCreate, FileResponse, FileUploadResponse
from ...database.crud.file import file_crud
from ...utils.storage import upload_file, generate_unique_filename, get_file_url
from ...utils.validator import validate_file
from ...database.models.file import FileType, FileStatus
from .auth import get_current_user

router = APIRouter(prefix="/files", tags=["files"])


@router.post("/upload", response_model=FileUploadResponse)
async def upload_file_endpoint(
    file: UploadFile = File(...),
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    file_data = await file.read()
    
    validation_result = validate_file(file_data, file.filename)
    
    if not validation_result.valid:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=validation_result.errors
        )
    
    unique_filename = generate_unique_filename(file.filename)
    file_path = await upload_file(
        file_data,
        unique_filename,
        str(current_user.id)
    )
    
    file_obj = FileCreate(
        filename=unique_filename,
        original_filename=file.filename,
        file_path=file_path,
        file_size=validation_result.size,
        file_type=FileType(validation_result.type),
        mime_type=file.content_type,
        width=getattr(validation_result, 'width', None),
        height=getattr(validation_result, 'height', None),
        duration=getattr(validation_result, 'duration', None),
        fps=getattr(validation_result, 'fps', None),
        metadata={}
    )
    
    db_file = file_crud.create(db, obj_in=file_obj, user_id=str(current_user.id))
    
    return FileUploadResponse(
        file_id=str(db_file.id),
        filename=db_file.filename,
        file_size=db_file.file_size,
        status=db_file.status.value
    )


@router.get("/{file_id}", response_model=FileResponse)
async def get_file(
    file_id: str,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    file = file_crud.get(db, id=file_id)
    
    if not file or file.user_id != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="File not found"
        )
    
    return file


@router.get("/", response_model=List[FileResponse])
async def list_files(
    file_type: FileType = None,
    skip: int = 0,
    limit: int = 100,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if file_type:
        return file_crud.get_by_type(db, str(current_user.id), file_type, skip, limit)
    else:
        return file_crud.get_by_user(db, str(current_user.id), skip, limit)


@router.delete("/{file_id}")
async def delete_file(
    file_id: str,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    file = file_crud.get(db, id=file_id)
    
    if not file or file.user_id != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="File not found"
        )
    
    from ...utils.storage import delete_file
    await delete_file(file.file_path)
    
    file_crud.delete(db, id=file_id)
    
    return {"message": "File deleted successfully"}


@router.get("/{file_id}/download")
async def download_file(
    file_id: str,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    from fastapi.responses import FileResponse
    
    file = file_crud.get(db, id=file_id)
    
    if not file or file.user_id != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="File not found"
        )
    
    from ...utils.storage import download_file
    file_data = await download_file(file.file_path)
    
    return FileResponse(
        file_path,
        media_type=file.mime_type,
        filename=file.original_filename
    )
