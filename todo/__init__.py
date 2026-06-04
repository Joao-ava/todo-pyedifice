from edifice import App
from todo.views import MainWindow


def main():
    App(MainWindow()).start()


if __name__ == "__main__":
    main()