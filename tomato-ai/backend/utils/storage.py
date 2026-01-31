"""
File storage utilities
"""
import os
import uuid
import shutil
from pathlib import Path
from typing import Optional, Tuple
import boto3
from botocore.exceptions import ClientError
from google.cloud import storage as gcs
from ..core.config import get_settings

settings = get_settings()


class StorageBackend:
    async def upload_file(self, file_data: bytes, filename: str, user_id: str) -> str:
        raise NotImplementedError
    
    async def download_file(self, file_path: str) -> bytes:
        raise NotImplementedError
    
    async def delete_file(self, file_path: str) -> bool:
        raise NotImplementedError
    
    def get_file_url(self, file_path: str) -> str:
        raise NotImplementedError


class LocalStorage(StorageBackend):
    def __init__(self):
        self.base_path = Path(settings.LOCAL_STORAGE_PATH)
        self.base_path.mkdir(parents=True, exist_ok=True)
    
    async def upload_file(self, file_data: bytes, filename: str, user_id: str) -> str:
        user_dir = self.base_path / user_id
        user_dir.mkdir(exist_ok=True)
        
        file_path = user_dir / filename
        with open(file_path, "wb") as f:
            f.write(file_data)
        
        return str(file_path)
    
    async def download_file(self, file_path: str) -> bytes:
        with open(file_path, "rb") as f:
            return f.read()
    
    async def delete_file(self, file_path: str) -> bool:
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
            return True
        except Exception:
            return False
    
    def get_file_url(self, file_path: str) -> str:
        return f"/files/{file_path}"


class S3Storage(StorageBackend):
    def __init__(self):
        self.s3_client = boto3.client(
            's3',
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_REGION
        )
        self.bucket_name = settings.S3_BUCKET_NAME
        self.prefix = settings.S3_BUCKET_PREFIX
    
    async def upload_file(self, file_data: bytes, filename: str, user_id: str) -> str:
        key = f"{self.prefix}/{user_id}/{filename}"
        
        try:
            self.s3_client.put_object(
                Bucket=self.bucket_name,
                Key=key,
                Body=file_data
            )
            return key
        except ClientError as e:
            raise Exception(f"S3 upload failed: {e}")
    
    async def download_file(self, file_path: str) -> bytes:
        try:
            response = self.s3_client.get_object(Bucket=self.bucket_name, Key=file_path)
            return response['Body'].read()
        except ClientError as e:
            raise Exception(f"S3 download failed: {e}")
    
    async def delete_file(self, file_path: str) -> bool:
        try:
            self.s3_client.delete_object(Bucket=self.bucket_name, Key=file_path)
            return True
        except ClientError:
            return False
    
    def get_file_url(self, file_path: str) -> str:
        return f"https://{self.bucket_name}.s3.{settings.AWS_REGION}.amazonaws.com/{file_path}"


class GCSStorage(StorageBackend):
    def __init__(self):
        self.client = gcs.Client()
        self.bucket_name = settings.S3_BUCKET_NAME
        self.prefix = settings.S3_BUCKET_PREFIX
    
    async def upload_file(self, file_data: bytes, filename: str, user_id: str) -> str:
        bucket = self.client.bucket(self.bucket_name)
        key = f"{self.prefix}/{user_id}/{filename}"
        blob = bucket.blob(key)
        
        blob.upload_from_string(file_data)
        return key
    
    async def download_file(self, file_path: str) -> bytes:
        bucket = self.client.bucket(self.bucket_name)
        blob = bucket.blob(file_path)
        return blob.download_as_bytes()
    
    async def delete_file(self, file_path: str) -> bool:
        try:
            bucket = self.client.bucket(self.bucket_name)
            blob = bucket.blob(file_path)
            blob.delete()
            return True
        except Exception:
            return False
    
    def get_file_url(self, file_path: str) -> str:
        return f"https://storage.googleapis.com/{self.bucket_name}/{file_path}"


def get_storage_backend() -> StorageBackend:
    if settings.STORAGE_TYPE == "s3":
        return S3Storage()
    elif settings.STORAGE_TYPE == "gcs":
        return GCSStorage()
    else:
        return LocalStorage()


storage_backend = get_storage_backend()


async def upload_file(file_data: bytes, filename: str, user_id: str) -> str:
    return await storage_backend.upload_file(file_data, filename, user_id)


async def download_file(file_path: str) -> bytes:
    return await storage_backend.download_file(file_path)


async def delete_file(file_path: str) -> bool:
    return await storage_backend.delete_file(file_path)


def get_file_url(file_path: str) -> str:
    return storage_backend.get_file_url(file_path)


def generate_unique_filename(original_filename: str) -> str:
    ext = Path(original_filename).suffix
    return f"{uuid.uuid4()}{ext}"


def get_file_size(file_path: str) -> int:
    return os.path.getsize(file_path)
