import unittest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../ai-photo-enhancer/backend')))

class TestFace(unittest.TestCase):
    def test_face_import(self):
        # Just check if we can import without syntax error
        try:
            from services.gfpgan import enhance_face_restore
            self.assertTrue(True)
        except ImportError:
            self.fail("Could not import GFPGAN service")

if __name__ == '__main__':
    unittest.main()
