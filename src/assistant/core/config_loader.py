from pathlib import Path
import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[3]
CONFIG_PATH = PROJECT_ROOT / "config" / "settings.yaml"


def load_settings():
    with open(CONFIG_PATH, "r", encoding="utf-8") as file:
        settings = yaml.safe_load(file)

    if not isinstance(settings, dict):
        raise ValueError("Invalid settings configuration.")

    return settings