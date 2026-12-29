
import logging
import time
from threading import Event

from src.assistant.resources.resource_manager import ResourceManager
from src.assistant.core.config_loader import load_settings
from src.assistant.identity.identity_manager import IdentityManager


class AssistantApp:

    def __init__(self):
        self.shutdown_event = Event()
        self.logger = logging.getLogger(__name__)

        # Load application settings
        self.settings = load_settings()
        self.identity_manager = IdentityManager(self.settings)

        # Resource monitoring configuration
        self.monitoring_enabled = self.settings["resources"]["monitoring_enabled"]
        ram_settings = self.settings["resources"]["ram"]

        self.resource_manager = ResourceManager(
            warning_threshold=ram_settings["warning_threshold"],
            critical_threshold=ram_settings["critical_threshold"]
        )

    def start(self):
        self.logger.info("Assistant application started.")

        identity = self.identity_manager.get_identity()

        self.logger.info(
            "Identity loaded | User: %s | Assistant: %s | Wake word: %s",
            identity["user_name"],
            identity["assistant_name"] or "Not configured",
            "Enabled" if identity["wake_word_enabled"] else "Disabled",
        )

        # Monitor system resources only when enabled
        if self.monitoring_enabled:

            stats = self.resource_manager.get_system_stats()

            self.logger.info(
                "System Resources | CPU: %.1f%% | RAM: %.2f/%.2f GB | Available: %.2f GB",
                stats["cpu_percent"],
                stats["ram_used_gb"],
                stats["ram_total_gb"],
                stats["ram_available_gb"],
            )

            if stats["status"] == "CRITICAL":
                self.logger.error(
                    "CRITICAL: RAM usage is very high! Available RAM: %.2f GB",
                    stats["ram_available_gb"]
                )

            elif stats["status"] == "WARNING":
                self.logger.warning(
                    "WARNING: RAM usage is getting high!"
                )

        else:
            self.logger.info("Resource monitoring is disabled.")

    def run(self):
        self.start()

        self.logger.info(
            "Application is ready. Press CTRL+C to stop."
        )

        while not self.shutdown_event.is_set():
            time.sleep(0.2)

    def shutdown(self):
        self.logger.info("Shutting down application...")
        self.shutdown_event.set()
        self.logger.info("Application stopped.")
