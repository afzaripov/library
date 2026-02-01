"""
Модуль с бизнес-логикой библиотеки.
"""

from models import Book
from storage import JSONStorage
from validators import validate_status


class Library:
    """
    Управляет коллекцией книг с поддержкой CRUD операций, фильтрации и поиска.
    
    Attributes:
        storage (JSONStorage): Объект для работы с файловым хранилищем
        books (list[Book]): Список всех книг в библиотеке (в памяти)
    """
    
    def __init__(self, filepath: str = "books.json"):
        """
        Инициализация библиотеки.
        
        Args:
            filepath: Путь к JSON файлу для хранения книг
        """
        self.storage = JSONStorage(filepath)
        self.books = self.storage.load_books()
    
    def add_book(
        self,
        title: str,
        authors: list[str],
        year: int,
        genres: list[str],
        status: str = "not_read"
    ) -> Book:
        """
        Добавляет новую книгу в библиотеку.
        
        Args:
            title: Название книги
            authors: Список авторов
            year: Год издания
            genres: Список жанров
            status: Статус прочтения (по умолчанию "not_read")
            
        Returns:
            Book: Созданная и добавленная книга
            
        Raises:
            ValueError: Если параметры не прошли валидацию
        """
        book = Book(title, authors, year, genres, status)
        self.books.append(book)
        self.storage.save_books(self.books)
        return book
    
    def get_all_books(self) -> list[Book]:
        """
        Возвращает все книги из библиотеки.
        
        Returns:
            list[Book]: Список всех книг
        """
        return self.books

    def get_book_by_id(self, book_id: int) -> Book | None:
        """
        Ищет книгу по уникальному идентификатору.
        
        Args:
            book_id: ID книги
            
        Returns:
            Book | None: Найденная книга или None если не найдена
        """
        for book in self.books:
            if book.id == book_id:
                return book
        return None

    def update_book_status(self, book_id: int, status: str) -> bool:
        """
        Обновляет статус прочтения книги.
        
        Args:
            book_id: ID книги
            status: Новый статус ("not_read", "reading", "finished")
            
        Returns:
            bool: True если обновлено успешно, False если книга не найдена
            
        Raises:
            ValueError: Если статус невалиден
        """
        validate_status(status)
        
        book = self.get_book_by_id(book_id)
        if book:
            book.status = status
            self.storage.save_books(self.books)
            return True
        return False
    
    def delete_book(self, book_id: int) -> bool:
        """
        Удаляет книгу из библиотеки.
        
        Args:
            book_id: ID книги для удаления
            
        Returns:
            bool: True если удалена успешно, False если книга не найдена
        """
        book = self.get_book_by_id(book_id)
        if book:
            self.books.remove(book)
            self.storage.save_books(self.books)
            return True
        return False

    def filter_books(self, **filters) -> list[Book]:
        """
        Фильтрует книги по заданным критериям.
        
        Поддерживаемые фильтры:
        - status: Статус прочтения (точное совпадение)
        - genre: Жанр (должен содержаться в списке жанров книги)
        - author: Автор (частичное совпадение, case-insensitive)
        - year: Год издания (точное совпадение)
        
        Args:
            **filters: Именованные параметры фильтрации
            
        Returns:
            list[Book]: Отфильтрованный список книг
            
        Example:
            library.filter_books(status="finished")
            library.filter_books(genre="Антиутопия", year=1949)
            library.filter_books(author="оруэлл")
        """
        filtered_books = self.books

        if "status" in filters:
            filtered_books = [book for book in filtered_books if book.status == filters["status"]]
        
        if "genre" in filters:
            filtered_books = [book for book in filtered_books if filters["genre"] in book.genres]

        if "author" in filters:
            query = filters["author"].lower()
            filtered_books = [
                book for book in filtered_books 
                if any(query in author.lower() for author in book.authors)
            ]
        
        if "year" in filters:
            filtered_books = [book for book in filtered_books if book.year == filters["year"]]

        return filtered_books
    
    def search_book(self, query: str) -> list[Book]:
        """
        Поиск книг по названию (частичное совпадение).
        
        Args:
            query: Поисковый запрос
            
        Returns:
            list[Book]: Список найденных книг (case-insensitive поиск)
            
        Example:
            library.search_book("мастер")  # Найдёт "Мастер и Маргарита"
        """
        return [book for book in self.books if query.lower() in book.title.lower()]