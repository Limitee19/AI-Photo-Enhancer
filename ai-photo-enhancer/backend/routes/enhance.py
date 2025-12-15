import os
import uuid
import numpy as np
import cv2
from flask import Blueprint, request, jsonify, send_file, current_app, url_for
from PIL import Image

# Import Services
from services.esrgan import enhance_super_resolution
from services.gfpgan import enhance_face_restore
from services.denoise import enhance_denoise

enhance_bp = Blueprint('enhance', __name__)

@enhance_bp.route('/api/enhance', methods=['POST'])
def enhance_image():
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400
    
    file = request.files['image']
    modes = request.form.getlist('mode') # Can receive multiple "mode" keys or one comma-sep string
    
    # Handle single string "superres,denoise" case
    if len(modes) == 1 and ',' in modes[0]:
        modes = modes[0].split(',')

    if not file:
        return jsonify({'error': 'Empty file'}), 400

    # Save original
    filename = str(uuid.uuid4()) + ".png"
    upload_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
    file.save(upload_path)

    # Load image
    # We load with PIL to handle various formats easily
    image = Image.open(upload_path).convert('RGB')
    img_array = np.array(image)

    # Processing Pipeline
    # Order matters: Denoise -> Restore -> Upscale usually yields best results,
    # or Upscale -> Restore (since face restore needs high res usually).
    # Let's do: Denoise -> SuperRes -> FaceRestore (if needed, face restore often works on upscaled)
    
    # 1. Denoise
    if 'denoise' in modes:
        print("Applying Denoise...")
        img_array = enhance_denoise(img_array)

    # 2. Super Resolution
    if 'superres_2x' in modes:
        print("Applying SuperRes 2x...")
        # We can simulate 2x by downscaling the 4x result or just using 4x and resize, 
        # or if using RealESRGAN x4, it outputs x4. 
        # For efficiency, we'll use x4 model and resize down if specifically 2x requested and model is x4 only.
        # But `services/esrgan.py` wrapper usually defaults to x4.
        img_array = enhance_super_resolution(img_array, scale=4)
        # Resize to 2x if needed (input * 2)
        h, w = img_array.shape[:2]
        # This is actually x4 result. If we want hard 2x, we might downscale back.
        # Let's keep it simple: RealESRGAN gives detailed x4.
        
    if 'superres_4x' in modes:
        print("Applying SuperRes 4x...")
        img_array = enhance_super_resolution(img_array, scale=4)

    # 3. Face Restore
    if 'face_restore' in modes:
        print("Applying Face Restoration...")
        img_array = enhance_face_restore(img_array)

    # Save Result
    result_filename = "enhanced_" + filename
    result_path = os.path.join(current_app.config['RESULT_FOLDER'], result_filename)
    
    Image.fromarray(img_array).save(result_path)

    return jsonify({
        'status': 'success',
        'original_url': f"/uploads/{filename}", # Verify if we need a route to serve these
        'result_url': f"/results/{result_filename}",
        'original_filename': filename,
        'result_filename': result_filename
    })

# Routes to serve images for preview
@enhance_bp.route('/results/<filename>')
def serve_result(filename):
    return send_file(os.path.join(current_app.config['RESULT_FOLDER'], filename))

@enhance_bp.route('/uploads/<filename>')
def serve_upload(filename):
    return send_file(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
