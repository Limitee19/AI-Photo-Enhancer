import os
import torch
import numpy as np
from PIL import Image
from basicsr.archs.rrdbnet_arch import RRDBNet
from realesrgan import RealESRGANer

# Attempt to load custom CUDA module for preprocessing if available
try:
    from backend.utils import bindings
    # Trigger build if needed, or import if already built. 
    # For simplicity in this script, we assume regular python execution 
    # and we might just use standard torch if not compiled.
    # In a real production env, we'd import the compiled .so/.pyd
    import cuda_preprocess
    USE_CUDA_PREPROCESS = True
except ImportError:
    USE_CUDA_PREPROCESS = False

class ESRGANService:
    def __init__(self, model_path='backend/models/realesrgan_x4.pth', tile=400, tile_pad=10, pre_pad=0):
        # Force CPU mode for Hugging Face Spaces
        self.device = torch.device('cpu')
        print(f"Active Device: {self.device}")
        
        # Initialize RRDBNet (standard for RealESRGAN x4 Plus)
        model = RRDBNet(num_in_ch=3, num_out_ch=3, num_feat=64, num_block=23, num_grow_ch=32, scale=4)
        
        self.upsampler = RealESRGANer(
            scale=4,
            model_path=model_path,
            model=model,
            tile=tile,
            tile_pad=tile_pad,
            pre_pad=pre_pad,
            half=False,  # CPU doesn't support half precision
            device=self.device
        )

    def enhance_super_resolution(self, img_array, scale=4):
        """
        Args:
            img_array: numpy array (H, W, C) in RGB or BGR
            scale: upscale factor (2 or 4)
        Returns:
            enhanced_img: numpy array
        """
        # If scale is 2, we might resize output or use a x2 model. 
        # Standard x4 model produces x4. We can downscale if needed or just return x4.
        
        # Inference
        output, _ = self.upsampler.enhance(img_array, outscale=scale)
        
        return output

# Singleton instance
_service = None

def get_esrgan_service():
    global _service
    if _service is None:
        # Check if model exists
        path = os.path.join(os.getcwd(), 'backend', 'models', 'RealESRGAN_x4plus.pth')
        # Fallback names
        if not os.path.exists(path):
             path = os.path.join(os.getcwd(), 'backend', 'models', 'realesrgan_x4.pth')
        
        _service = ESRGANService(model_path=path)
    return _service

def enhance_super_resolution(image, scale=4):
    """
    Wrapper function called by routes.
    image: PIL Image or numpy array
    """
    if isinstance(image, Image.Image):
        image = np.array(image)
        
    service = get_esrgan_service()
    result = service.enhance_super_resolution(image, scale=scale)
    return result
