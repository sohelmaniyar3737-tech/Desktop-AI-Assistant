
import unittest
from unittest.mock import patch

from src.assistant.perception.screen_perception import ScreenPerception


class TestScreenPerception(unittest.TestCase):

    @patch(
        "src.assistant.perception.screen_perception.ScreenCapture"
    )
    @patch(
        "src.assistant.perception.screen_perception.WindowDetector"
    )
    @patch(
        "src.assistant.perception.screen_perception.ImageEncoder"
    )
    @patch(
        "src.assistant.perception.screen_perception.VisualChangeDetector"
    )
    def test_observe_returns_unified_data(
        self,
        mock_change,
        mock_encoder,
        mock_window,
        mock_capture
    ):
        capture = mock_capture.return_value
        window = mock_window.return_value
        encoder = mock_encoder.return_value
        change = mock_change.return_value

        capture.capture_frame.return_value = {
            "width": 1920,
            "height": 1080,
            "pixels": b"test",
            "captured_at": 123.0,
        }

        window.get_active_window.return_value = {
            "window_title": "VS Code",
            "process_name": "Code.exe",
            "process_id": 1234,
        }

        encoder.encode.return_value = b"jpeg-data"
        change.has_changed.return_value = True

        pipeline = ScreenPerception()
        pipeline.start()

        result = pipeline.observe()

        self.assertEqual(
            result["active_window"]["process_name"],
            "Code.exe"
        )

        self.assertEqual(result["screen"]["width"], 1920)
        self.assertEqual(result["screen"]["format"], "JPEG")
        self.assertEqual(result["screen"]["image"], b"jpeg-data")
        self.assertTrue(result["screen"]["visual_changed"])

        pipeline.stop()

        capture.start.assert_called_once()
        capture.stop.assert_called_once()
        change.reset.assert_called_once()

    def test_observe_before_start_raises_error(self):
        pipeline = ScreenPerception()

        with self.assertRaises(RuntimeError):
            pipeline.observe()


if __name__ == "__main__":
    unittest.main()
