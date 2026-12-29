
import unittest

from src.assistant.identity.identity_manager import IdentityManager


class TestIdentityManager(unittest.TestCase):

    def test_default_user_name(self):
        settings = {
            "assistant": {
                "default_user_name": "Sir",
                "assistant_name": None
            }
        }

        identity = IdentityManager(settings)

        self.assertEqual(identity.user_name, "Sir")

    def test_wake_word_disabled_without_assistant_name(self):
        settings = {
            "assistant": {
                "default_user_name": "Sir",
                "assistant_name": None
            }
        }

        identity = IdentityManager(settings)

        self.assertFalse(identity.wake_word_enabled)

    def test_custom_assistant_name(self):
        settings = {
            "assistant": {
                "default_user_name": "Sir",
                "assistant_name": "Friday"
            }
        }

        identity = IdentityManager(settings)

        self.assertEqual(identity.assistant_name, "Friday")
        self.assertTrue(identity.wake_word_enabled)

    def test_custom_user_name(self):
        settings = {
            "assistant": {
                "default_user_name": "Sohel",
                "assistant_name": None
            }
        }

        identity = IdentityManager(settings)

        self.assertEqual(identity.user_name, "Sohel")


if __name__ == "__main__":
    unittest.main()
