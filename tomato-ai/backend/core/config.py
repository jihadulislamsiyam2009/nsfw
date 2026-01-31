"""
Core Configuration for Tomato AI
"""
from typing import Optional, List
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # Application
    APP_NAME: str = "Tomato AI"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    ENVIRONMENT: str = "development"

    # API
    API_PREFIX: str = "/api/v1"
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000

    # Database
    DATABASE_URL: str
    DATABASE_POOL_SIZE: int = 20
    DATABASE_MAX_OVERFLOW: int = 10

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    REDIS_CACHE_TTL: int = 3600

    # RabbitMQ
    RABBITMQ_URL: str = "amqp://guest:guest@localhost:5672/"
    RABBITMQ_DEFAULT_USER: str = "guest"
    RABBITMQ_DEFAULT_PASS: str = "guest"

    # JWT
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # Storage
    STORAGE_TYPE: str = "local"  # local, s3, gcs
    LOCAL_STORAGE_PATH: str = "./storage"
    AWS_ACCESS_KEY_ID: str = ""
    AWS_SECRET_ACCESS_KEY: str = ""
    AWS_REGION: str = "us-east-1"
    S3_BUCKET_NAME: str = "tomato-ai-files"
    S3_BUCKET_PREFIX: str = "uploads"

    # GPU
    GPU_ENABLED: bool = True
    GPU_MEMORY_FRACTION: float = 0.9
    CUDA_VISIBLE_DEVICES: str = "0"
    TORCH_CUDA_ARCH_LIST: str = "7.0 7.5 8.0 8.6+PTX"

    # Celery
    CELERY_BROKER_URL: str = "amqp://guest:guest@localhost:5672/"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/1"
    CELERY_TASK_TRACK_STARTED: bool = True
    CELERY_TASK_TIME_LIMIT: int = 3600
    CELERY_WORKER_PREFETCH_MULTIPLIER: int = 4

    # Rate Limiting
    RATE_LIMIT_REQUESTS: int = 100
    RATE_LIMIT_PERIOD: int = 60
    RATE_LIMIT_PER_USER: int = 1000

    # File Upload
    MAX_FILE_SIZE: int = 104857600  # 100MB
    MAX_PHOTO_SIZE: int = 52428800  # 50MB
    MAX_VIDEO_SIZE: int = 536870912  # 512MB
    ALLOWED_PHOTO_EXTENSIONS: str = ".jpg,.jpeg,.png,.webp,.bmp,.tiff"
    ALLOWED_VIDEO_EXTENSIONS: str = ".mp4,.mov,.avi,.mkv,.webm"

    # AI Processing
    DEFAULT_UPSCALE_SCALE: int = 2
    MAX_UPSCALE_SCALE: int = 8
    BATCH_SIZE: int = 4
    NUM_WORKERS: int = 4

    # Model Paths
    MODEL_DIR: str = "./models"
    REALESRGAN_MODEL_PATH: str = "./models/RealESRGAN_x4plus.pth"
    SWINIR_MODEL_PATH: str = "./models/swinir_realworld_x4.pth"
    GFPGAN_MODEL_PATH: str = "./models/GFPGANv1.4.pth"
    CODEFORMER_MODEL_PATH: str = "./models/codeformer.pth"
    RIFE_MODEL_PATH: str = "./models/RIFE_HD_v4.pth"

    # Email
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    EMAIL_FROM: str = "noreply@tomatoai.com"

    # OAuth
    GOOGLE_CLIENT_ID: str = ""
    GOOGLE_CLIENT_SECRET: str = ""
    GOOGLE_REDIRECT_URI: str = "http://localhost:3000/auth/google/callback"
    GITHUB_CLIENT_ID: str = ""
    GITHUB_CLIENT_SECRET: str = ""
    GITHUB_REDIRECT_URI: str = "http://localhost:3000/auth/github/callback"

    # Stripe
    STRIPE_SECRET_KEY: str = ""
    STRIPE_WEBHOOK_SECRET: str = ""
    STRIPE_PRICE_ID_BASIC: str = ""
    STRIPE_PRICE_ID_PRO: str = ""
    STRIPE_PRICE_ID_ENTERPRISE: str = ""

    # Monitoring
    SENTRY_DSN: str = ""
    PROMETHEUS_ENABLED: bool = True
    PROMETHEUS_PORT: int = 9090

    # CORS
    CORS_ORIGINS: str = "http://localhost:3000,http://localhost:8000"
    CORS_ALLOW_CREDENTIALS: bool = True

    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "json"
    LOG_FILE: str = "./logs/tomato_ai.log"

    # WebSocket
    WS_HEARTBEAT_INTERVAL: int = 30
    WS_MAX_CONNECTIONS: int = 1000

    # CDN
    CDN_ENABLED: bool = False
    CDN_URL: str = "https://cdn.tomatoai.com"
    CLOUDFLARE_API_KEY: str = ""
    CLOUDFLARE_ZONE_ID: str = ""

    # Backup
    BACKUP_ENABLED: bool = True
    BACKUP_SCHEDULE: str = "0 2 * * *"
    BACKUP_RETENTION_DAYS: int = 30

    class Config:
        env_file = ".env"
        case_sensitive = True

    @property
    def cors_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]

    @property
    def allowed_photo_extensions_list(self) -> List[str]:
        return [ext.strip() for ext in self.ALLOWED_PHOTO_EXTENSIONS.split(",")]

    @property
    def allowed_video_extensions_list(self) -> List[str]:
        return [ext.strip() for ext in self.ALLOWED_VIDEO_EXTENSIONS.split(",")]


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
