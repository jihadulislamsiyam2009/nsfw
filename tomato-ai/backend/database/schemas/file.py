"""
Pydantic schemas for File model
"""
from datetime import datetime
from typing import Optional, Dict, Any
from pydantic import BaseModel, Field
from ..database.models.file import FileType, FileStatus


class FileBase(BaseModel):
    filename: str
    file_type: FileType


class FileCreate(FileBase):
    original_filename: str
    file_path: str
    file_size: int
    mime_type: str
    width: Optional[int] = None
    height: Optional[int] = None
    duration: Optional[int] = None
    fps: Optional[int] = None
    metadata: Optional[Dict[str, Any]] = {}


class FileUpdate(BaseModel):
    status: Optional[FileStatus] = None
    is_processed: Optional[bool] = None
    processed_file_id: Optional[str] = None
    thumbnail_path: Optional[str] = None
    cdn_url: Optional[str] = None


class FileInDB(FileBase):
    id: str
    user_id: str
    original_filename: str
    file_path: str
    file_size: int
    mime_type: str
    width: Optional[int]
    height: Optional[int]
    duration: Optional[int]
    fps: Optional[int]
    status: FileStatus
    is_processed: bool
    processed_file_id: Optional[str]
    thumbnail_path: Optional[str]
    metadata: Dict[str, Any]
    cdn_url: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class FileResponse(FileInDB):
    pass


class FileUploadResponse(BaseModel):
    file_id: str
    filename: str
    file_size: int
    upload_url: Optional[str] = None
    status: str
