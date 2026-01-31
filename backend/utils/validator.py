"""
File validation utilities
"""
import magic
from typing import Tuple, Optional
from PIL import Image
import cv2
from ..core.config import get_settings

settings = get_settings()


class FileValidationResult:
    def __init__(self, valid: bool, errors: Optional[list] = None, **kwargs):
        self.valid = valid
        self.errors = errors or []
        self.__dict__.update(kwargs)
    
    @property
    def size(self) -> Optional[int]:
        return getattr(self, '_size', None)
    
    @size.setter
    def size(self, value: int):
        self._size = value
    
    @property
    def type(self) -> Optional[str]:
        return getattr(self, '_type', None)
    
    @type.setter
    def type(self, value: str):
        self._type = value


def validate_image_file(file_data: bytes, filename: str) -> FileValidationResult:
    errors = []
    
    try:
        img = Image.open(io.BytesIO(file_data))
        width, height = img.size
        file_size = len(file_data)
        
        if file_size > settings.MAX_PHOTO_SIZE:
            errors.append(f"File too large. Maximum size: {settings.MAX_PHOTO_SIZE / (1024*1024):.0f}MB")
        
        ext = Path(filename).suffix.lower()
        if ext not in settings.allowed_photo_extensions_list:
            errors.append(f"Invalid file type. Allowed: {settings.ALLOWED_PHOTO_EXTENSIONS}")
        
        mime_type = magic.from_buffer(file_data, mime=True)
        if not mime_type.startswith('image/'):
            errors.append(f"Invalid MIME type: {mime_type}")
        
        if errors:
            return FileValidationResult(valid=False, errors=errors)
        
        return FileValidationResult(
            valid=True,
            size=file_size,
            type="photo",
            width=width,
            height=height,
            format=img.format,
            mime_type=mime_type
        )
    
    except Exception as e:
        return FileValidationResult(valid=False, errors=[f"Invalid image file: {str(e)}"])


def validate_video_file(file_data: bytes, filename: str) -> FileValidationResult:
    errors = []
    
    try:
        import tempfile
        import os
        
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp:
            tmp.write(file_data)
            tmp_path = tmp.name
        
        try:
            cap = cv2.VideoCapture(tmp_path)
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            fps = int(cap.get(cv2.CAP_PROP_FPS))
            frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            duration = frame_count / fps if fps > 0 else 0
            cap.release()
            
            file_size = len(file_data)
            
            if file_size > settings.MAX_VIDEO_SIZE:
                errors.append(f"File too large. Maximum size: {settings.MAX_VIDEO_SIZE / (1024*1024):.0f}MB")
            
            ext = Path(filename).suffix.lower()
            if ext not in settings.allowed_video_extensions_list:
                errors.append(f"Invalid file type. Allowed: {settings.ALLOWED_VIDEO_EXTENSIONS}")
            
            mime_type = magic.from_buffer(file_data[:4096], mime=True)
            if not mime_type.startswith('video/'):
                errors.append(f"Invalid MIME type: {mime_type}")
            
            os.unlink(tmp_path)
            
            if errors:
                return FileValidationResult(valid=False, errors=errors)
            
            return FileValidationResult(
                valid=True,
                size=file_size,
                type="video",
                width=width,
                height=height,
                fps=fps,
                duration=int(duration),
                frame_count=frame_count,
                mime_type=mime_type
            )
        
        except Exception:
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)
            raise
    
    except Exception as e:
        return FileValidationResult(valid=False, errors=[f"Invalid video file: {str(e)}"])


def validate_file(file_data: bytes, filename: str) -> FileValidationResult:
    ext = Path(filename).suffix.lower()
    
    if ext in settings.allowed_photo_extensions_list:
        return validate_image_file(file_data, filename)
    elif ext in settings.allowed_video_extensions_list:
        return validate_video_file(file_data, filename)
    else:
        return FileValidationResult(
            valid=False,
            errors=[f"Unsupported file type. Allowed: {settings.ALLOWED_PHOTO_EXTENSIONS}, {settings.ALLOWED_VIDEO_EXTENSIONS}"]
        )


def get_file_info(file_path: str) -> dict:
    try:
        img = Image.open(file_path)
        return {
            "width": img.width,
            "height": img.height,
            "format": img.format,
            "mode": img.mode
        }
    except:
        try:
            cap = cv2.VideoCapture(file_path)
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            fps = int(cap.get(cv2.CAP_PROP_FPS))
            frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            duration = frame_count / fps if fps > 0 else 0
            cap.release()
            
            return {
                "width": width,
                "height": height,
                "fps": fps,
                "duration": int(duration),
                "frame_count": frame_count
            }
        except:
            return {}
