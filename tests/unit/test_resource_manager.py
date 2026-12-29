
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from src.assistant.resources.resource_manager import ResourceManager


class TestResourceManager(unittest.TestCase):

    def setUp(self):
        self.manager = ResourceManager()

    def check_ram_status(self, percentage):
        fake_memory = SimpleNamespace(
            total=8 * (1024 ** 3),
            used=percentage / 100 * 8 * (1024 ** 3),
            available=(100 - percentage) / 100 * 8 * (1024 ** 3),
            percent=percentage,
        )

        with patch(
            "src.assistant.resources.resource_manager.psutil.virtual_memory",
            return_value=fake_memory
        ), patch(
            "src.assistant.resources.resource_manager.psutil.cpu_percent",
            return_value=10.0
        ):
            return self.manager.get_system_stats()["status"]

    def test_normal_status(self):
        self.assertEqual(self.check_ram_status(79), "NORMAL")

    def test_warning_at_80_percent(self):
        self.assertEqual(self.check_ram_status(80), "WARNING")

    def test_warning_at_89_percent(self):
        self.assertEqual(self.check_ram_status(89), "WARNING")

    def test_critical_at_90_percent(self):
        self.assertEqual(self.check_ram_status(90), "CRITICAL")


if __name__ == "__main__":
    unittest.main()
