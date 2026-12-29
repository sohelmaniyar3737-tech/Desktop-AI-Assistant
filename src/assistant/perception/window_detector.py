
import ctypes
from ctypes import wintypes

import psutil


class WindowDetector:

    def get_active_window(self):
        user32 = ctypes.windll.user32

        hwnd = user32.GetForegroundWindow()

        if not hwnd:
            return None

        title_length = user32.GetWindowTextLengthW(hwnd)

        title_buffer = ctypes.create_unicode_buffer(title_length + 1)

        user32.GetWindowTextW(
            hwnd,
            title_buffer,
            title_length + 1
        )

        process_id = wintypes.DWORD()

        user32.GetWindowThreadProcessId(
            hwnd,
            ctypes.byref(process_id)
        )

        try:
            process = psutil.Process(process_id.value)
            process_name = process.name()

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            process_name = "Unknown"

        return {
            "window_title": title_buffer.value,
            "process_name": process_name,
            "process_id": process_id.value,
        }
