
class IdentityManager:

    def __init__(self, settings):
        assistant_settings = settings.get("assistant", {})

        self.user_name = assistant_settings.get(
            "default_user_name", "Sir"
        )

        self.assistant_name = assistant_settings.get(
            "assistant_name"
        )

    @property
    def wake_word_enabled(self):
        return bool(self.assistant_name)

    def get_identity(self):
        return {
            "user_name": self.user_name,
            "assistant_name": self.assistant_name,
            "wake_word_enabled": self.wake_word_enabled,
        }
