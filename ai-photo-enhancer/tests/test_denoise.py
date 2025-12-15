import unittest
import numpy as np
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../ai-photo-enhancer/backend')))
from services.denoise import enhance_denoise

class TestDenoise(unittest.TestCase):
    def test_denoise_run(self):
        # Create random noisy image
        img = np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)
        result = enhance_denoise(img)
        self.assertEqual(result.shape, img.shape)

if __name__ == '__main__':
    unittest.main()
