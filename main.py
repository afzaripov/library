"""
Точка входа в приложение "Моя библиотека".
"""

from library import Library
from cli import CLI


def main():
    """
    Главная функция запуска приложения.
    """
    library = Library("books.json")

    cli = CLI(library)
    cli.run()


if __name__ == "__main__":
    main()