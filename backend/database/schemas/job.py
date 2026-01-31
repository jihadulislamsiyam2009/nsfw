"""
Pydantic schemas for Job model
"""
from datetime import datetime
from typing import Optional, Dict, Any
from pydantic import BaseModel, Field
from ..database.models.job import JobType, JobStatus


class JobBase(BaseModel):
    job_type: JobType
    settings: Dict[str, Any] = Field(default_factory=dict)


class JobCreate(JobBase):
    file_id: str


class JobUpdate(BaseModel):
    status: Optional[JobStatus] = None
    progress: Optional[int] = Field(None, ge=0, le=100)
    current_step: Optional[str] = None
    result: Optional[Dict[str, Any]] = None
    output_file_id: Optional[str] = None
    output_path: Optional[str] = None
    output_size: Optional[int] = None
    error_message: Optional[str] = None
    metrics: Optional[Dict[str, Any]] = None


class JobInDB(JobBase):
    id: str
    user_id: str
    file_id: str
    status: JobStatus
    result: Dict[str, Any]
    celery_task_id: Optional[str]
    progress: int
    current_step: Optional[str]
    started_at: Optional[datetime]
    completed_at: Optional[datetime]
    estimated_completion: Optional[datetime]
    output_file_id: Optional[str]
    output_path: Optional[str]
    output_size: Optional[int]
    credits_used: int
    error_message: Optional[str]
    retry_count: int
    max_retries: int
    metrics: Dict[str, Any]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class JobResponse(JobInDB):
    pass


class JobListResponse(BaseModel):
    jobs: list[JobResponse]
    total: int
    page: int
    per_page: int


class JobProgressUpdate(BaseModel):
    job_id: str
    progress: int = Field(..., ge=0, le=100)
    current_step: Optional[str] = None


class JobComplete(BaseModel):
    job_id: str
    output_path: str
    metrics: Dict[str, Any]


class JobFailed(BaseModel):
    job_id: str
    error_message: str
