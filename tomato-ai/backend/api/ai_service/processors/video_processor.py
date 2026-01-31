"""
Video Processor for AI enhancement
"""
from typing import Dict, Any, Optional, list
import cv2
import numpy as np
from PIL import Image
from ..models import RealESRGAN, SwinIR, RIFE
from .photo_processor import photo_processor


class VideoProcessor:
    def __init__(self):
        self.resrgan_2x = None
        self.resrgan_4x = None
        self.swinir = None
        self.rife = None
    
    def _get_model(self, model_name: str, **kwargs):
        if model_name == "resrgan_2x":
            if self.resrgan_2x is None:
                self.resrgan_2x = RealESRGAN(scale=2)
            return self.resrgan_2x
        elif model_name == "resrgan_4x":
            if self.resrgan_4x is None:
                self.resrgan_4x = RealESRGAN(scale=4)
            return self.resrgan_4x
        elif model_name == "swinir":
            if self.swinir is None:
                self.swinir = SwinIR()
            return self.swinir
        elif model_name == "rife":
            if self.rife is None:
                self.rife = RIFE()
            return self.rife
        return None
    
    async def process(
        self,
        input_path: str,
        output_path: str,
        settings: Dict[str, Any],
        progress_callback: Optional[callable] = None
    ) -> Dict[str, Any]:
        """
        Process video with selected enhancements
        """
        cap = cv2.VideoCapture(input_path)
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        temp_output = output_path.replace('.mp4', '_temp.mp4')
        out = cv2.VideoWriter(temp_output, fourcc, fps, (width, height))
        
        total_steps = frame_count
        processed_frames = []
        
        try:
            frame_idx = 0
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame_pil = Image.fromarray(frame_rgb)
                
                processed_frame = frame_pil
                
                if settings.get('upscale', False):
                    scale = settings.get('scale', 2)
                    model = self._get_model(f"resrgan_{scale}x")
                    processed_frame = model.upscale(processed_frame)
                
                if settings.get('denoise', False):
                    model = self._get_model("swinir")
                    processed_frame = model.denoise(processed_frame)
                
                processed_frames.append(np.array(processed_frame))
                
                if progress_callback and frame_idx % 10 == 0:
                    progress = (frame_idx / total_steps) * 100
                    progress_callback(progress, f"Processing frame {frame_idx}/{frame_count}")
                
                frame_idx += 1
            
            cap.release()
            out.release()
            
            if settings.get('interpolate', False):
                if progress_callback:
                    progress_callback(80, "Interpolating frames")
                
                multiplier = settings.get('interpolation_multiplier', 2)
                interpolated_frames = self._interpolate_frames(processed_frames, multiplier)
                processed_frames = interpolated_frames
                fps = fps * multiplier
            
            final_output = self._write_video(processed_frames, output_path, fps)
            
            metrics = {
                'original_fps': fps // (settings.get('interpolation_multiplier', 1) if settings.get('interpolate') else 1),
                'processed_fps': fps,
                'original_frames': frame_count,
                'processed_frames': len(processed_frames),
                'original_resolution': f"{width}x{height}",
                'processed_resolution': f"{processed_frames[0].shape[1]}x{processed_frames[0].shape[0]}"
            }
            
            return {
                'output_path': output_path,
                'metrics': metrics,
                'success': True
            }
        
        except Exception as e:
            cap.release()
            out.release()
            return {
                'output_path': input_path,
                'error': str(e),
                'success': False
            }
    
    def _interpolate_frames(self, frames: list[np.ndarray], multiplier: int) -> list[np.ndarray]:
        if multiplier <= 1 or len(frames) < 2:
            return frames
        
        model = self._get_model("rife")
        interpolated_frames = []
        
        for i in range(len(frames) - 1):
            interpolated_frames.append(frames[i])
            
            frame1 = Image.fromarray(frames[i])
            frame2 = Image.fromarray(frames[i + 1])
            
            for j in range(1, multiplier):
                timestep = j / multiplier
                interpolated = model.interpolate_frame(frame1, frame2, timestep)
                interpolated_frames.append(np.array(interpolated))
        
        interpolated_frames.append(frames[-1])
        return interpolated_frames
    
    def _write_video(
        self,
        frames: list[np.ndarray],
        output_path: str,
        fps: int
    ) -> str:
        if len(frames) == 0:
            return output_path
        
        height, width = frames[0].shape[:2]
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        for frame in frames:
            frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
            out.write(frame_bgr)
        
        out.release()
        return output_path
    
    def extract_frames(
        self,
        input_path: str,
        output_dir: str,
        fps: Optional[int] = None
    ) -> list[str]:
        cap = cv2.VideoCapture(input_path)
        original_fps = int(cap.get(cv2.CAP_PROP_FPS))
        
        if fps is None:
            fps = original_fps
        
        frame_interval = original_fps // fps if fps > 0 else 1
        
        frame_paths = []
        frame_idx = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            if frame_idx % frame_interval == 0:
                frame_path = f"{output_dir}/frame_{frame_idx:06d}.png"
                cv2.imwrite(frame_path, frame)
                frame_paths.append(frame_path)
            
            frame_idx += 1
        
        cap.release()
        return frame_paths
    
    def merge_frames(
        self,
        frame_paths: list[str],
        output_path: str,
        fps: int = 30
    ) -> str:
        if not frame_paths:
            return output_path
        
        first_frame = cv2.imread(frame_paths[0])
        height, width = first_frame.shape[:2]
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        for frame_path in frame_paths:
            frame = cv2.imread(frame_path)
            out.write(frame)
        
        out.release()
        return output_path


video_processor = VideoProcessor()
