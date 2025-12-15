import cv2
import numpy as np
from PIL import Image

def enhance_denoise(image, strength=10):
    """
    Simple denoising using OpenCV optimized Non-Local Means Denoising.
    For production AI, we would load a DnCNN PyTorch model, but to keep dependencies
    manageable given the requested scope, we use high-quality CV2 algos.
    """
    if isinstance(image, Image.Image):
        image = np.array(image)

    # Denoise expects BGR if using opencv functions that depend on color space, 
    # but fastNlMeansDenoisingColored works on BGR usually.
    # Convert RGB to BGR
    img_bgr = image[:, :, ::-1]
    
    # h = strength (filter strength). 
    # hColor = same as h usually.
    # templateWindowSize = 7 (odd)
    # searchWindowSize = 21 (odd)
    denoised_bgr = cv2.fastNlMeansDenoisingColored(img_bgr, None, strength, strength, 7, 21)
    
    # Convert back to RGB
    denoised_rgb = denoised_bgr[:, :, ::-1]
    
    return denoised_rgb
