
import unittest
from io import BytesIO

from PIL import Image

from src.assistant.perception.visual_change_detector import (
    VisualChangeDetector
)


class TestVisualChangeDetector(unittest.TestCase):

    def create_image(self, color):
        image = Image.new("RGB", (160, 90), color)

        buffer = BytesIO()
        image.save(buffer, format="PNG")

        return buffer.getvalue()

    def setUp(self):
        self.detector = VisualChangeDetector(threshold=8.0)

    def test_first_frame_returns_true(self):
        image = self.create_image("white")

        self.assertTrue(self.detector.has_changed(image))

    def test_identical_frame_returns_false(self):
        image = self.create_image("white")

        self.detector.has_changed(image)

        self.assertFalse(self.detector.has_changed(image))

    def test_significant_change_returns_true(self):
        self.detector.has_changed(
            self.create_image("white")
        )

        changed = self.detector.has_changed(
            self.create_image("black")
        )

        self.assertTrue(changed)

    def test_reset_clears_previous_frame(self):
        image = self.create_image("white")

        self.detector.has_changed(image)
        self.detector.reset()

        self.assertTrue(self.detector.has_changed(image))

    def test_empty_image_raises_error(self):
        with self.assertRaises(ValueError):
            self.detector.has_changed(b"")


if __name__ == "__main__":
    unittest.main()
