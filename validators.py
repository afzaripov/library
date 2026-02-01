"""
Модуль валидации данных для библиотеки.
Каждая функция проверяет корректность входных данных и выбрасывает ValueError если невалидно.
"""


def validate_title(title: str) -> None:
    """
    Валидация названия книги.
    
    Args:
        title: Название книги
        
    Raises:
        ValueError: Если название не строка или пустое
    """
    if not isinstance(title, str):
        raise ValueError("'title' должен быть строкой")

    if not title.strip():
        raise ValueError("'title' не может быть пустым")


def validate_authors(authors: list[str]) -> None:
    """
    Валидация списка авторов.
    
    Args:
        authors: Список авторов книги
        
    Raises:
        ValueError: Если список пуст или содержит невалидные элементы
    """
    if len(authors) == 0:
        raise ValueError("'authors' не может быть пустым")

    for author in authors:
        if not isinstance(author, str):
            raise ValueError("'authors' должен быть списком строк")

        if not author.strip():
            raise ValueError("Элементы 'authors' не могут быть пустыми")


def validate_year(year: int) -> None:
    """
    Валидация года издания.
    
    Args:
        year: Год издания книги
        
    Raises:
        ValueError: Если год не целое число или вне диапазона 1000-2100
    """
    if not isinstance(year, int):
        raise ValueError("'year' должен быть числом")

    if not 1000 <= year <= 2100:
        raise ValueError("'year' должен находиться в диапазоне от 1000 до 2100")


def validate_genres(genres: list[str]) -> None:
    """
    Валидация списка жанров.
    
    Args:
        genres: Список жанров книги
        
    Raises:
        ValueError: Если список пуст или содержит невалидные элементы
    """
    if len(genres) == 0:
        raise ValueError("'genres' не может быть пустым")

    for genre in genres:
        if not isinstance(genre, str):
            raise ValueError("'genres' должен быть списком строк")

        if not genre.strip():
            raise ValueError("Элементы 'genres' не могут быть пустыми")


def validate_status(status: str) -> None:
    """
    Валидация статуса прочтения.
    
    Args:
        status: Статус книги (один из: "not_read", "reading", "finished")
        
    Raises:
        ValueError: Если статус не строка или не входит в список валидных статусов
    """
    VALID_STATUSES = {"not_read", "reading", "finished"}

    if not isinstance(status, str):
        raise ValueError("'status' должен быть строкой")

    if status not in VALID_STATUSES:
        raise ValueError(
            f"'status' должен быть одним из: {', '.join(VALID_STATUSES)}"
        )