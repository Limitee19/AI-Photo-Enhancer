# Deployment Guide - Hugging Face Spaces

## Prerequisites
- GitHub account (username: Limitee19)
- Hugging Face account (create at https://huggingface.co/join)

## Step 1: Initialize Git Repository

```bash
cd "d:\DATA FAFA\PROJECT PKL\PhotoEnhance"
git init
git add .
git commit -m "Initial commit: AI Photo Enhancer"
```

## Step 2: Push to GitHub

```bash
# Create a new repository on GitHub first at https://github.com/new
# Name it: ai-photo-enhancer

git remote add origin https://github.com/Limitee19/ai-photo-enhancer.git
git branch -M main
git push -u origin main
```

## Step 3: Create Hugging Face Space

1. Go to https://huggingface.co/new-space
2. Fill in the details:
   - **Space name**: `ai-photo-enhancer`
   - **License**: MIT
   - **SDK**: Docker
   - **Visibility**: Public (or Private if you prefer)
3. Click "Create Space"

## Step 4: Push to Hugging Face

```bash
# Add Hugging Face remote
git remote add hf https://huggingface.co/spaces/Limitee19/ai-photo-enhancer

# Push to Hugging Face
git push hf main
```

## Step 5: Wait for Build

- Hugging Face will automatically build your Docker container
- This may take 10-15 minutes
- Monitor the build logs in the Hugging Face Space page

## Step 6: Test Your Space

Once deployed, your app will be available at:
`https://huggingface.co/spaces/Limitee19/ai-photo-enhancer`

## Troubleshooting

### Build Fails
- Check the build logs in Hugging Face
- Ensure all dependencies in `requirements.txt` are correct
- Verify Dockerfile syntax

### App Doesn't Start
- Check that port 7860 is exposed
- Verify `app.py` is in the root directory
- Check application logs

### Models Not Loading
- The app will auto-download GFPGAN and RealESRGAN models on first run
- This may take a few minutes
- Check logs for download progress

## Updating Your Space

```bash
# Make changes to your code
git add .
git commit -m "Update: description of changes"
git push hf main
```

## Performance Notes

- **CPU Mode**: The app runs on CPU, expect 30-60 seconds per image
- **Memory**: Ensure your Space has at least 4GB RAM
- **Upgrade**: For faster processing, upgrade to a GPU Space (paid)

## Support

For issues, create an issue on GitHub:
https://github.com/Limitee19/ai-photo-enhancer/issues
