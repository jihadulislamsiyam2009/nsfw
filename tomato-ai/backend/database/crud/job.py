"""
CRUD operations for Job model
"""
from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from ..database.models.job import Job, JobType, JobStatus
from ..database.schemas.job import JobCreate, JobUpdate


class JobCRUD:
    def get(self, db: Session, id: str) -> Optional[Job]:
        return db.query(Job).filter(Job.id == id).first()

    def get_by_user(
        self, db: Session, user_id: str, skip: int = 0, limit: int = 100
    ) -> List[Job]:
        return (
            db.query(Job)
            .filter(Job.user_id == user_id)
            .order_by(Job.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_file(
        self, db: Session, file_id: str
    ) -> List[Job]:
        return db.query(Job).filter(Job.file_id == file_id).all()

    def get_active_jobs(
        self, db: Session, user_id: str
    ) -> List[Job]:
        return (
            db.query(Job)
            .filter(
                and_(
                    Job.user_id == user_id,
                    Job.status.in_([JobStatus.PENDING, JobStatus.PROCESSING])
                )
            )
            .order_by(Job.created_at.desc())
            .all()
        )

    def get_completed_jobs(
        self, db: Session, user_id: str, skip: int = 0, limit: int = 100
    ) -> List[Job]:
        return (
            db.query(Job)
            .filter(and_(Job.user_id == user_id, Job.status == JobStatus.COMPLETED))
            .order_by(Job.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_failed_jobs(
        self, db: Session, user_id: str, skip: int = 0, limit: int = 100
    ) -> List[Job]:
        return (
            db.query(Job)
            .filter(and_(Job.user_id == user_id, Job.status == JobStatus.FAILED))
            .order_by(Job.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_type(
        self, db: Session, user_id: str, job_type: JobType, skip: int = 0, limit: int = 100
    ) -> List[Job]:
        return (
            db.query(Job)
            .filter(and_(Job.user_id == user_id, Job.job_type == job_type))
            .order_by(Job.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_multi(
        self, db: Session, skip: int = 0, limit: int = 100
    ) -> List[Job]:
        return db.query(Job).offset(skip).limit(limit).all()

    def create(self, db: Session, obj_in: JobCreate, user_id: str) -> Job:
        db_obj = Job(
            user_id=user_id,
            **obj_in.model_dump()
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(
        self, db: Session, db_obj: Job, obj_in: JobUpdate
    ) -> Job:
        update_data = obj_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update_status(
        self, db: Session, job_id: str, status: JobStatus
    ) -> Optional[Job]:
        job = self.get(db, job_id)
        if job:
            job.status = status
            db.add(job)
            db.commit()
            db.refresh(job)
            return job
        return None

    def update_progress(
        self, db: Session, job_id: str, progress: int, current_step: Optional[str] = None
    ) -> Optional[Job]:
        job = self.get(db, job_id)
        if job:
            job.progress = progress
            if current_step:
                job.current_step = current_step
            db.add(job)
            db.commit()
            db.refresh(job)
            return job
        return None

    def delete(self, db: Session, id: str) -> Optional[Job]:
        obj = self.get(db, id)
        if obj:
            db.delete(obj)
            db.commit()
        return obj

    def increment_retry(self, db: Session, job_id: str) -> Optional[Job]:
        job = self.get(db, job_id)
        if job:
            job.retry_count += 1
            db.add(job)
            db.commit()
            db.refresh(job)
            return job
        return None


job_crud = JobCRUD()
