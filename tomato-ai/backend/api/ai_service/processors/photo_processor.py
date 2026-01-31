"""
Photo Processor for AI enhancement
"""
from typing import Dict, Any, Optional
from PIL import Image
import numpy as np
from ..models import RealESRGAN, SwinIR, GFPGAN


class PhotoProcessor:
    def __init__(self):
        self.resrgan_2x = None
        self.resrgan_4x = None
        self.swinir = None
        self.gfpgan = None
    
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
        elif model_name == "gfpgan":
            if self.gfpgan is None:
                self.gfpgan = GFPGAN()
            return self.gfpgan
        return None
    
    async def process(
        self,
        input_image: Image.Image,
        settings: Dict[str, Any],
        progress_callback: Optional[callable] = None
    ) -> Dict[str, Any]:
        """
        Process photo with selected enhancements
        """
        result_image = input_image.copy()
        original_size = input_image.size
        steps = []
        total_steps = 0
        
        if settings.get('upscale', False):
            total_steps += 1
        if settings.get('denoise', False):
            total_steps += 1
        if settings.get('face_enhance', False):
            total_steps += 1
        if settings.get('restore', False):
            total_steps += 1
        
        current_step = 0
        
        try:
            if settings.get('upscale', False):
                scale = settings.get('scale', 2)
                model = self._get_model(f"resrgan_{scale}x")
                
                if progress_callback:
                    current_step += 1
                    progress_callback((current_step / total_steps) * 100, "Upscaling")
                
                result_image = model.upscale(result_image)
                steps.append(f"Upscaled {scale}x")
            
            if settings.get('denoise', False):
                model = self._get_model("swinir")
                
                if progress_callback:
                    current_step += 1
                    progress_callback((current_step / total_steps) * 100, "Denoising")
                
                result_image = model.denoise(result_image)
                steps.append("Denoised")
            
            if settings.get('face_enhance', False):
                model = self._get_model("gfpgan")
                
                if progress_callback:
                    current_step += 1
                    progress_callback((current_step / total_steps) * 100, "Enhancing faces")
                
                result_image = model.enhance(result_image)
                steps.append("Face enhanced")
            
            if settings.get('restore', False):
                model = self._get_model("swinir")
                
                if progress_callback:
                    current_step += 1
                    progress_callback((current_step / total_steps) * 100, "Restoring")
                
                result_image = model.restore(result_image)
                steps.append("Restored")
            
            metrics = self._calculate_metrics(input_image, result_image)
            
            return {
                'image': result_image,
                'original_size': original_size,
                'processed_size': result_image.size,
                'steps': steps,
                'metrics': metrics,
                'success': True
            }
        
        except Exception as e:
            return {
                'image': input_image,
                'error': str(e),
                'success': False
            }
    
    def _calculate_metrics(self, original: Image.Image, processed: Image.Image) -> Dict[str, Any]:
        orig_array = np.array(original)
        proc_array = np.array(processed)
        
        mse = np.mean((orig_array - proc_array) ** 2) if orig_array.shape == proc_array.shape else 0
        psnr = 20 * np.log10(255.0 / np.sqrt(mse)) if mse > 0 else float('inf')
        
        area_improvement = (processed.size[0] * processed.size[1]) / (original.size[0] * original.size[1])
        
        return {
            'psnr': float(psnr),
            'area_improvement': float(area_improvement),
            'original_resolution': f"{original.size[0]}x{original.size[1]}",
            'processed_resolution': f"{processed.size[0]}x{processed.size[1]}"
        }


photo_processor = PhotoProcessor()
