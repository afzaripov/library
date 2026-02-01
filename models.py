"""
Модуль с моделями данных для библиотеки.
"""

import time

from validators import (
    validate_title,
    validate_authors,
    validate_year,
    validate_genres,
    validate_status,
)


class Book:
    """
    Представляет книгу в библиотеке.
    
    Attributes:
        id (int): Уникальный идентификатор книги
        title (str): Название книги
        authors (list[str]): Список авторов
        year (int): Год издания
        genres (list[str]): Список жанров
        status (str): Статус прочтения ("not_read", "reading", "finished")
    """

    def _generate_id(self) -> int:
        """
        Генерирует уникальный ID для книги.
        
        Returns:
            int: Уникальный идентификатор (timestamp в микросекундах)
        """
        return int(time.time() * 1000000)

    def __init__(
        self,
        title: str,
        authors: list[str],
        year: int,
        genres: list[str],
        status: str = "not_read",
        book_id: int = None,
    ):
        """
        Создание новой книги.
        
        Args:
            title: Название книги
            authors: Список авторов
            year: Год издания
            genres: Список жанров
            status: Статус прочтения (по умолчанию "not_read")
            book_id: ID книги (если None — генерируется автоматически)
            
        Raises:
            ValueError: Если любой из параметров невалиден
        """
        validate_title(title)
        validate_authors(authors)
        validate_year(year)
        validate_genres(genres)
        validate_status(status)

        self.id = book_id if book_id is not None else self._generate_id()

        self.title = title
        self.authors = authors
        self.year = year
        self.genres = genres
        self.status = status

    def to_dict(self) -> dict:
        """
        Преобразует книгу в словарь для сохранения в JSON.
        
        Returns:
            dict: Словарь с данными книги
            
        Example:
            {
                "id": 1706875432123456,
                "title": "1984",
                "authors": ["Джордж Оруэлл"],
                "year": 1949,
                "genres": ["Антиутопия"],
                "status": "finished"
            }
        """
        return {
            "id": self.id,
            "title": self.title,
            "authors": self.authors,
            "year": self.year,
            "genres": self.genres,
            "status": self.status,
        }

    @staticmethod
    def from_dict(data: dict) -> 'Book':
        """
        Создает объект Book из словаря (при загрузке из JSON).
        
        Args:
            data: Словарь с данными книги
            
        Returns:
            Book: Новый объект книги
            
        Example:
            data = {"id": 123, "title": "1984", "authors": [...], ...}
            book = Book.from_dict(data)
        """
        return Book(
            book_id=data["id"],
            title=data["title"],
            authors=data["authors"],
            year=data["year"],
            genres=data["genres"],
            status=data["status"],
        )

    def __str__(self) -> str:
        """
        Читаемое строковое представление книги для вывода пользователю.
        
        Returns:
            str: Форматированная строка с информацией о книге
            
        Example:
            '1984' (1949 - Джордж Оруэлл [Антиутопия, Классика] - Статус: Прочитана)
        """
        authors = ", ".join(self.authors)
        genres = ", ".join(self.genres)

        status_map = {
            "not_read": "Не прочитана",
            "reading": "Читаю",
            "finished": "Прочитана",
        }

        return f"'{self.title}' ({self.year} - {authors} [{genres}] - Статус: {status_map[self.status]})"

    def __repr__(self) -> str:
        """
        Техническое представление книги (для отладки).
        
        Returns:
            str: Строка вида Book(id=123, title='1984', year=1949)
        """
        return f"Book(id={self.id}, title={self.title}, year={self.year})"
    
    