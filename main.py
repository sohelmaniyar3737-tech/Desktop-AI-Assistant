from src.assistant.core.logging_config import setup_logging

from src.assistant.core.app import AssistantApp


def main():
    setup_logging()

    app = AssistantApp()

    try:
        app.run()
    except KeyboardInterrupt:
        app.shutdown()


if __name__ == "__main__":
    main()
