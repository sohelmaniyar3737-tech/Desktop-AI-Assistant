
import time
import mss


class ScreenCapture:

    def __init__(self, monitor_index=1):
        self.monitor_index = monitor_index
        self._capture = None
        self._monitor = None

    def start(self):
        if self._capture is not None:
            return

        self._capture = mss.mss()

        monitors = self._capture.monitors

        if self.monitor_index >= len(monitors):
            self._capture.close()
            self._capture = None
            raise ValueError("Selected monitor does not exist.")

        self._monitor = monitors[self.monitor_index]

    def capture_frame(self):
        if self._capture is None:
            raise RuntimeError("Screen capture is not started.")

        screenshot = self._capture.grab(self._monitor)

        return {
            "width": screenshot.width,
            "height": screenshot.height,
            "pixels": screenshot.bgra,
            "captured_at": time.monotonic(),
        }

    def stop(self):
        if self._capture is not None:
            self._capture.close()
            self._capture = None
            self._monitor = None
