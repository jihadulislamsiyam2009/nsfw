"""
Celery Application Configuration
"""
from celery import Celery
from ..core.config import get_settings

settings = get_settings()

celery_app = Celery(
    'tomato_ai',
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
    include=[
        'workers.gpu_workers.photo_worker',
        'workers.gpu_workers.video_worker',
    ]
)

celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
    task_track_started=True,
    task_time_limit=settings.CELERY_TASK_TIME_LIMIT,
    worker_prefetch_multiplier=settings.CELERY_WORKER_PREFETCH_MULTIPLIER,
    task_acks_late=True,
    worker_disable_rate_limits=False,
)
