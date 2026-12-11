from logic import *


def main() -> None:
    """will Create the application, to show the window, and should start the event loop."""
    application = QApplication([])
    window = Logic()
    window.show()
    application.exec()


if __name__ == '__main__':
    main()