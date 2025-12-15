# AI Photo Enhancer

A comprehensive web application for AI-based photo enhancement, featuring Super-Resolution (Real-ESRGAN), Face Restoration (GFPGAN), and Denoising, with CUDA-accelerated preprocessing.

## Features
- **Super-Resolution**: Upscale images 2x or 4x using Real-ESRGAN.
- **Face Restoration**: Restore blurry faces using GFPGAN.
- **Denoise**: Remove noise while preserving details.
- **CUDA Acceleration**: Custom C++ kernels for resizing and normalization.
- **Modern UI**: Drag-and-drop interface with Before/After comparison slider.

## Project Structure
```
ai-photo-enhancer/
│── backend/
│   ├── app.py              # Flask Server
│   ├── routes/             # API Routes
│   ├── services/           # AI Model Wrappers
│   ├── utils/              # CUDA/C++ Modules
│   ├── templates/          # HTML Templates
│   └── models/             # AI Weights (Place .pth files here)
│── frontend/               # Static Assets (CSS/JS)
│── tests/                  # Unit Tests
│── requirements.txt
└── README.md
```

## Prerequisites
- **Python 3.8+**
- **NVIDIA GPU** with CUDA Toolkit (v11.8+ recommended, v13.x supported)
- **C++ Compiler** (MSVC on Windows, GCC/Clang on Linux) for building extensions.

## Setup Instructions

### 1. Install Dependencies
First, create a virtual environment:
```bash
python -m venv venv
source venv/Scripts/activate  # Git Bash
# or: venv\Scripts\activate   # CMD/PowerShell
```

**Important:** Install PyTorch with CUDA 11.8 support first:
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

Then install the rest of the requirements:
```bash
pip install -r requirements.txt
```

### 2. Download Models
Place the following model weights in `backend/models/`:
- `RealESRGAN_x4plus.pth` (or `realesrgan_x4.pth`)
- `GFPGANv1.3.pth` (or `gfpgan.pth`)

### 3. Build CUDA Module
This project uses a custom C++/CUDA extension for preprocessing.
```bash
cd backend/utils
python bindings.py build_ext --inplace
```
*Note: If compilation fails, the application can run in CPU-fallback mode (if logic implemented in python), but CUDA performance will be missing.*

### 4. Run the Application
Navigate to the `backend` folder and run Flask:
```bash
cd backend
python app.py
```
Acess the app at: `http://localhost:5000`

## API Usage

**Endpoint:** `POST /api/enhance`

**Form Data:**
- `image`: The image file.
- `mode`: Comma-separated or multiple keys: `superres_4x`, `denoise`, `face_restore`.

**Response:**
```json
{
  "status": "success",
  "result_url": "/results/enhanced_uuid.png",
  "original_url": "/uploads/uuid.png"
}
```

## Testing
Run the test suite:
## Troubleshooting
### BasicsR / Wheel Error / "metadata-generation-failed"
If you encounter errors installing `basicsr` (often related to 'long path' or 'metadata generation'), run this command manually in a terminal (PowerShell):
```powershell
$env:TMP="C:\tmp"; $env:TEMP="C:\tmp"; mkdir C:\tmp -Force
pip install "numpy<2" basicsr --no-build-isolation
```
Then run `pip install -r requirements.txt` again.

### Numpy Error
Ensure `numpy` is version < 2.0. The project requires `numpy<2` due to dependencies.

