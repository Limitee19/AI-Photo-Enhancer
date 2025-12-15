import os
import sys

# Add the ai-photo-enhancer directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'ai-photo-enhancer'))

# Import and run the Flask app
from backend.app import app

if __name__ == '__main__':
    # Hugging Face Spaces uses port 7860 by default
    port = int(os.environ.get('PORT', 7860))
    app.run(host='0.0.0.0', port=port, debug=False)
