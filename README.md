---
title: AI Photo Enhancer
emoji: 🎨
colorFrom: indigo
colorTo: purple
sdk: docker
pinned: false
license: mit
---

# AI Photo Enhancer 🎨

An AI-powered photo enhancement application that uses state-of-the-art models to restore and upscale images.

## Features

- **Face Restoration**: Enhance facial details using GFPGAN
- **Super Resolution**: Upscale images up to 4x using RealESRGAN
- **Denoising**: Remove noise from images
- **Interactive Comparison**: Side-by-side slider to compare original and enhanced images

## Usage

1. Upload an image (JPG, PNG)
2. The app will automatically enhance it
3. Use the slider to compare original vs enhanced
4. Download the enhanced result

## Models Used

- **GFPGAN**: Towards Real-World Blind Face Restoration with Generative Facial Prior
  - Paper: https://arxiv.org/abs/2101.04061
  - GitHub: https://github.com/TencentARC/GFPGAN

- **RealESRGAN**: Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data
  - Paper: https://arxiv.org/abs/2107.10833
  - GitHub: https://github.com/xinntao/Real-ESRGAN

## Performance Note

This Space runs on CPU, so processing may take 30-60 seconds per image. For faster results, consider running locally with a GPU.

## Local Development

```bash
# Clone the repository
git clone https://huggingface.co/spaces/Limitee19/ai-photo-enhancer

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

## Credits

Created by [Limitee19](https://github.com/Limitee19)

## License

MIT License - See LICENSE file for details
