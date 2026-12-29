
from io import BytesIO

from PIL import Image


class ImageEncoder:

    def __init__(self, quality=75, max_width=1920):
        self.quality = quality
        self.max_width = max_width

    def encode(self, frame):
        width = frame["width"]
        height = frame["height"]
        pixels = frame["pixels"]

        if not pixels:
            raise ValueError("Frame contains no pixel data.")

        image = Image.frombytes(
            "RGB",
            (width, height),
            pixels,
            "raw",
            "BGRX"
        )

        if image.width > self.max_width:
            new_height = round(
                image.height * self.max_width / image.width
            )

            image = image.resize(
                (self.max_width, new_height),
                Image.Resampling.LANCZOS
            )

        output = BytesIO()

        image.save(
            output,
            format="JPEG",
            quality=self.quality,
            optimize=True
        )

        return output.getvalue()
