"""
Photo Processing Worker
"""
import os
from PIL import Image
from sqlalchemy.orm import Session
from ...database.session import SessionLocal
from ...database.crud.job import job_crud
from ...database.crud.file import file_crud
from ...database.crud.user import user_crud
from ...database.models.job import JobStatus
from ...utils.storage import download_file, upload_file, generate_unique_filename
from ...api.ai_service.processors.photo_processor import photo_processor
from ...api.websocket.manager import manager

celery_app = Celery('tomato_ai')


@celery_app.task(bind=True, name='workers.gpu_workers.photo_worker.process_photo')
def process_photo(self, job_id: str, file_id: str, settings_dict: dict):
    db: Session = SessionLocal()
    
    try:
        job = job_crud.get(db, id=job_id)
        if not job:
            return {"error": "Job not found"}
        
        job_crud.update_status(db, job_id, JobStatus.PROCESSING)
        job_crud.update(db, db_obj=job, obj_in={'celery_task_id': self.request.id})
        
        file = file_crud.get(db, id=file_id)
        if not file:
            raise Exception("File not found")
        
        def progress_callback(progress: float, step: str):
            job_crud.update_progress(db, job_id, int(progress), step)
            manager.send_job_progress(
                str(job.user_id),
                job_id,
                int(progress)
            )
        
        file_data = download_file(file.file_path)
        input_image = Image.open(io.BytesIO(file_data))
        
        result = photo_processor.process(input_image, settings_dict, progress_callback)
        
        if not result.get('success'):
            raise Exception(result.get('error', 'Processing failed'))
        
        output_buffer = io.BytesIO()
        result['image'].save(output_buffer, format='PNG')
        output_buffer.seek(0)
        output_data = output_buffer.getvalue()
        
        output_filename = generate_unique_filename(f"processed_{file.filename}")
        output_path = upload_file(
            output_data,
            output_filename,
            str(job.user_id)
        )
        
        from ...database.schemas.file import FileCreate, FileType
        output_file = FileCreate(
            filename=output_filename,
            original_filename=f"processed_{file.original_filename}",
            file_path=output_path,
            file_size=len(output_data),
            file_type=FileType.PROCESSED,
            mime_type='image/png',
            width=result['processed_size'][0],
            height=result['processed_size'][1],
            metadata={'source_file_id': str(file.id)}
        )
        
        db_output_file = file_crud.create(db, obj_in=output_file, user_id=str(job.user_id))
        
        job_crud.update(
            db,
            db_obj=job,
            obj_in={
                'status': JobStatus.COMPLETED,
                'output_file_id': str(db_output_file.id),
                'output_path': output_path,
                'output_size': len(output_data),
                'result': result,
                'metrics': result.get('metrics', {}),
                'progress': 100
            }
        )
        
        file_crud.mark_as_processed(db, file_id, str(db_output_file.id))
        
        manager.send_job_complete(
            str(job.user_id),
            job_id,
            {
                'output_file_id': str(db_output_file.id),
                'output_path': output_path,
                'metrics': result.get('metrics', {})
            }
        )
        
        return {
            'status': 'success',
            'output_path': output_path,
            'metrics': result.get('metrics', {})
        }
    
    except Exception as e:
        job_crud.update_status(db, job_id, JobStatus.FAILED)
        job_crud.update(
            db,
            db_obj=job,
            obj_in={'error_message': str(e)}
        )
        
        if job.credits_used > 0:
            user_crud.update_credits(db, str(job.user_id), job.credits_used)
        
        raise e
    
    finally:
        db.close()
