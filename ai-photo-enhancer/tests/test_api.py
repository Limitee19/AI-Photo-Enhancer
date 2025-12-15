import unittest
import os
import sys
# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../ai-photo-enhancer/backend')))

from app import create_app
from io import BytesIO

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()
        self.app.config['TESTING'] = True

    def test_home_page(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_enhance_no_file(self):
        response = self.client.post('/api/enhance', data={})
        self.assertEqual(response.status_code, 400)

    # Note: We skip full model inference test in standard unit test to avoid long wait/GPU requirement on CI
    # but we can test logic flow with a mock if needed.
    def test_enhance_flow_dry(self):
        # Create dummy image
        from PIL import Image
        img_byte_arr = BytesIO()
        Image.new('RGB', (64, 64), color='red').save(img_byte_arr, format='PNG')
        img_byte_arr.seek(0)
        
        # Test just denoise (fastest)
        response = self.client.post('/api/enhance', data={
            'image': (img_byte_arr, 'test.png'),
            'mode': 'denoise' 
        })
        # Expect 200 JSON
        self.assertEqual(response.status_code, 200)
        self.assertIn('result_url', response.json)

if __name__ == '__main__':
    unittest.main()
