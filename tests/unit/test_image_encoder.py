import unittest
from io import BytesIO

from PIL import Image

from src.assistant.perception.image_encoder import ImageEncoder


class TestImageEncoder(unittest.TestCase):

    def setUp(self):
        self.encoder = ImageEncoder(
            quality=75,
            max_width=1920
        )

    def test_encode_returns_jpeg(self):
        frame = {
            "width": 2,
            "height": 2,
            "pixels": bytes([0, 0, 255, 255] * 4)
        }

        result = self.encoder.encode(frame)

        self.assertTrue(result.startswith(b"\xff\xd8"))
        self.assertTrue(result.endswith(b"\xff\xd9"))

    def test_resize_large_image(self):
        encoder = ImageEncoder(max_width=2)

        frame = {
            "width": 4,
            "height": 2,
            "pixels": bytes([0, 0, 255, 255] * 8)
        }

        result = encoder.encode(frame)
        image = Image.open(BytesIO(result))

        self.assertEqual(image.size, (2, 1))

    def test_empty_pixels_raise_error(self):
        frame = {
            "width": 2,
            "height": 2,
            "pixels": b""
        }

        with self.assertRaises(ValueError):
            self.encoder.encode(frame)


if __name__ == "__main__":
    unittest.main()