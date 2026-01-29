from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class FileCreate(BaseModel):
    path: str = Field(min_length=1, max_length=500)
    language: str | None = None


class FileUpdate(BaseModel):
    content: str


class FileOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    project_id: str
    path: str
    content: str | None = None
    language: str
    created_at: datetime
    updated_at: datetime | None


class FileRenameRequest(BaseModel):
    new_path: str = Field(min_length=1, max_length=500)
