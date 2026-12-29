
from src.assistant.perception.screen_capture import ScreenCapture
from src.assistant.perception.window_detector import WindowDetector
from src.assistant.perception.image_encoder import ImageEncoder
from src.assistant.perception.visual_change_detector import (
    VisualChangeDetector
)


class ScreenPerception:

    def __init__(self, monitor_index=1):
        self.screen_capture = ScreenCapture(monitor_index)
        self.window_detector = WindowDetector()
        self.image_encoder = ImageEncoder()
        self.change_detector = VisualChangeDetector(
            threshold=8.0
        )

        self._started = False

    def start(self):
        if self._started:
            return

        self.screen_capture.start()
        self._started = True

    def observe(self):
        if not self._started:
            raise RuntimeError(
                "Screen perception is not started."
            )

        # Step 1: Detect active window
        active_window = self.window_detector.get_active_window()

        # Step 2: Capture desktop frame
        frame = self.screen_capture.capture_frame()

        # Step 3: Encode frame
        encoded_image = self.image_encoder.encode(frame)
        visual_changed = self.change_detector.has_changed(
            encoded_image
        )

        # Step 4: Return unified observation
        return {
            "active_window": active_window,
            "screen": {
                "width": frame["width"],
                "height": frame["height"],
                "captured_at": frame["captured_at"],
                "image": encoded_image,
                "format": "JPEG",
                "visual_changed": visual_changed,
            },
        }

    def stop(self):
        if self._started:
            self.screen_capture.stop()
            self.change_detector.reset()
            self._started = False