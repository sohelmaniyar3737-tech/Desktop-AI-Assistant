
from io import BytesIO

from PIL import Image, ImageChops, ImageStat


class VisualChangeDetector:

    def __init__(self, threshold=8.0, sample_size=(160, 90)):
        self.threshold = threshold
        self.sample_size = sample_size
        self._previous_frame = None

    def has_changed(self, image_bytes):

        if not image_bytes:
            raise ValueError("Image data cannot be empty.")

        with Image.open(BytesIO(image_bytes)) as image:
            current_frame = image.convert("L").resize(
                self.sample_size,
                Image.Resampling.BILINEAR
            )

        if self._previous_frame is None:
            self._previous_frame = current_frame.copy()
            return True

        difference = ImageChops.difference(
            self._previous_frame,
            current_frame
        )

        mean_difference = ImageStat.Stat(difference).mean[0]

        self._previous_frame = current_frame.copy()

        return mean_difference >= self.threshold

    def reset(self):
        self._previous_frame = None
