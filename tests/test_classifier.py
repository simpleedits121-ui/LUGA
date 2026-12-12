import unittest

from luga.classifier import classify

class ClassifierTests(unittest.TestCase):
    def test_texture(self):
        self.assertEqual(classify("a.ktx2"), "textures")

    def test_executable(self):
        self.assertEqual(classify("game.exe"), "executables")

    def test_unknown(self):
        self.assertEqual(classify("x.unknown"), "other")

if __name__ == "__main__":
    unittest.main()
