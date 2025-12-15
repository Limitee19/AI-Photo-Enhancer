import os
import torch
import numpy as np
from PIL import Image
from gfpgan import GFPGANer

class GFPGANService:
    def __init__(self, model_path='backend/models/gfpgan.pth', upscale=2):
        # Force CPU mode for Hugging Face Spaces
        self.device = torch.device('cpu')
        
        self.restorer = GFPGANer(
            model_path=model_path,
            upscale=upscale,
            arch='clean',
            channel_multiplier=2,
            bg_upsampler=None, # Can link ESRGAN here if we want unified pipeline
            device=self.device
        )

    def enhance_face_restore(self, img_array):
        """
        Args:
            img_array: numpy array (H, W, C) BGR typically for OpenCV/GFPGAN
        Returns:
            enhanced_img: numpy array
        """
        # GFPGAN expect BGR usually if passing to cv2, but library handles it.
        # We assume input is RGB from PIL -> converted to np.
        # The library often works with BGR if using cv2 inside, but let's check.
        # Standard GFPGANer.enhance takes input (BGR recommended).
        
        # Logic: Input -> BGR -> Enhance -> RGB
        if img_array.shape[2] == 3:
             # Assume RGB, convert to BGR
             img_input = img_array[:, :, ::-1]
        else:
             img_input = img_array

        _, _, output = self.restorer.enhance(
            img_input,
            has_aligned=False,
            only_center_face=False,
            paste_back=True,
            weight=0.5
        )
        
        # Convert back to RGB
        output = output[:, :, ::-1]
        return output

_service = None

def get_gfpgan_service():
    global _service
    if _service is None:
        path = os.path.join(os.getcwd(), 'backend', 'models', 'GFPGANv1.3.pth')
        if not os.path.exists(path):
            path = os.path.join(os.getcwd(), 'backend', 'models', 'gfpgan.pth')
            
        _service = GFPGANService(model_path=path)
    return _service

def enhance_face_restore(image):
    if isinstance(image, Image.Image):
        image = np.array(image)
        
    service = get_gfpgan_service()
    return service.enhance_face_restore(image)
