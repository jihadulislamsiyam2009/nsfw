"""
API Routes - Jobs
"""
from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
from ...database.session import get_db
from ...database.schemas.job import JobCreate, JobResponse, JobListResponse, JobUpdate
from ...database.crud.job import job_crud
from ...database.crud.user import user_crud
from ...workers.celery_app import celery_app
from .auth import get_current_user

router = APIRouter(prefix="/jobs", tags=["jobs"])


def check_credit_balance(user, credits_required: int) -> bool:
    return user.credits_remaining >= credits_required


@router.post("/photo", response_model=JobResponse, status_code=status.HTTP_201_CREATED)
async def create_photo_job(
    job_data: JobCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    credits_required = 5
    
    if not check_credit_balance(current_user, credits_required):
        raise HTTPException(
            status_code=status.HTTP_402_PAYMENT_REQUIRED,
            detail=f"Insufficient credits. Required: {credits_required}, Available: {current_user.credits_remaining}"
        )
    
    job = job_crud.create(db, obj_in=job_data, user_id=str(current_user.id))
    
    user_crud.update_credits(db, str(current_user.id), -credits_required)
    
    celery_app.send_task(
        'workers.gpu_workers.photo_worker.process_photo',
        args=[str(job.id), job.file_id, job.settings],
        queue='photo_processing'
    )
    
    return job


@router.post("/video", response_model=JobResponse, status_code=status.HTTP_201_CREATED)
async def create_video_job(
    job_data: JobCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    credits_required = 50
    
    if not check_credit_balance(current_user, credits_required):
        raise HTTPException(
            status_code=status.HTTP_402_PAYMENT_REQUIRED,
            detail=f"Insufficient credits. Required: {credits_required}, Available: {current_user.credits_remaining}"
        )
    
    job = job_crud.create(db, obj_in=job_data, user_id=str(current_user.id))
    
    user_crud.update_credits(db, str(current_user.id), -credits_required)
    
    celery_app.send_task(
        'workers.gpu_workers.video_worker.process_video',
        args=[str(job.id), job.file_id, job.settings],
        queue='video_processing'
    )
    
    return job


@router.get("/{job_id}", response_model=JobResponse)
async def get_job(
    job_id: str,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    job = job_crud.get(db, id=job_id)
    
    if not job or job.user_id != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found"
        )
    
    return job


@router.get("/", response_model=JobListResponse)
async def list_jobs(
    status: str = None,
    skip: int = 0,
    limit: int = 100,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    jobs = job_crud.get_user_jobs(db, str(current_user.id), skip, limit)
    
    return JobListResponse(
        jobs=jobs,
        total=len(jobs),
        page=skip // limit + 1,
        per_page=limit
    )


@router.put("/{job_id}/cancel")
async def cancel_job(
    job_id: str,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    job = job_crud.get(db, id=job_id)
    
    if not job or job.user_id != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found"
        )
    
    if job.status not in ['pending', 'processing']:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Job cannot be cancelled"
        )
    
    if job.celery_task_id:
        celery_app.control.revoke(job.celery_task_id, terminate=True)
    
    from ...database.models.job import JobStatus
    user_crud.update_credits(db, str(current_user.id), job.credits_used)
    
    job_crud.update_status(db, job_id, JobStatus.CANCELLED)
    
    return {"message": "Job cancelled successfully"}


@router.delete("/{job_id}")
async def delete_job(
    job_id: str,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    job = job_crud.get(db, id=job_id)
    
    if not job or job.user_id != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found"
        )
    
    job_crud.delete(db, id=job_id)
    
    return {"message": "Job deleted successfully"}
