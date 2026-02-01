"""
Модуль для работы с хранилищем книг (JSON файл).
"""

import json
import os.path
from models import Book


class JSONStorage:
    """
    Управляет сохранением и загрузкой книг в/из JSON файла.
    
    Attributes:
        filepath (str): Путь к JSON файлу для хранения
    """
    
    def __init__(self, filepath: str = "books.json"):
        """
        Инициализация хранилища.
        
        Args:
            filepath: Путь к JSON файлу для хранения книг (по умолчанию "books.json")
        """
        self.filepath = filepath
        self._ensure_file_exists()

    
    def _ensure_file_exists(self) -> None:
        """
        Создает пустой JSON файл если он не существует.
        
        Создаёт файл с пустым массивом [] для хранения книг.
        """
        if not os.path.isfile(self.filepath):
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump([], f, ensure_ascii=False, indent=2)

    
    def load_books(self) -> list[Book]:
        """
        Загружает книги из JSON файла.
        
        Returns:
            list[Book]: Список объектов Book. Возвращает пустой список если:
                - Файл не найден
                - JSON файл повреждён
                
        Example:
            storage = JSONStorage("books.json")
            books = storage.load_books()
        """
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                json_data = json.load(f)
            
            return [Book.from_dict(d) for d in json_data]
        
        except FileNotFoundError:
            return []
        
        except json.JSONDecodeError:
            return []


    def save_books(self, books: list[Book]) -> None:
        """
        Сохраняет книги в JSON файл.
        
        Полностью перезаписывает файл новыми данными.
        
        Args:
            books: Список объектов Book для сохранения
            
        Example:
            storage = JSONStorage("books.json")
            storage.save_books([book1, book2])
        """
        data = [book.to_dict() for book in books]
        
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)