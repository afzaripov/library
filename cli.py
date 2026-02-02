"""
Модуль консольного интерфейса для библиотеки.
"""

from library import Library


class CLI:
    """
    Консольный интерфейс для управления библиотекой книг.
    
    Attributes:
        library (Library): Объект библиотеки для работы с данными
    """
    
    def __init__(self, library: Library):
        """
        Инициализация CLI.
        
        Args:
            library: Объект Library для работы с данными
        """
        self.library = library

    def run(self) -> None:
        """
        Главный цикл программы.
        
        Показывает меню и обрабатывает выбор пользователя до выхода.
        """
        while True:
            self.show_menu()

            choice = input().strip()
            
            if choice == "1":
                self.add_book_interactive()
            elif choice == "2":
                self.show_all_books()
            elif choice == "3":
                self.find_book_by_id_interactive()
            elif choice == "4":
                self.update_status_interactive()
            elif choice == "5":
                self.delete_book_interactive()
            elif choice == "6":
                self.filter_books_interactive()
            elif choice == "7":
                self.search_books_interactive()
            elif choice == "8":
                print("\nДо свидания!")
                break
            else:
                print("\n✗ Неверный выбор. Попробуйте снова.")

    def show_menu(self) -> None:
        """
        Выводит главное меню приложения.
        """
        print("\n" + "="*40)
        print("         МОЯ БИБЛИОТЕКА")
        print("="*40)
        print("1. Добавить книгу")
        print("2. Показать все книги")
        print("3. Найти книгу по ID")
        print("4. Изменить статус прочтения")
        print("5. Удалить книгу")
        print("6. Фильтровать книги")
        print("7. Поиск по названию")
        print("8. Выход")
        print("="*40)
        print("Выберите действие (1-8): ", end="")

    def add_book_interactive(self) -> None:
        """
        Интерактивное добавление книги.
        
        Запрашивает у пользователя все данные и добавляет книгу в библиотеку.
        """
        print("\n=== ДОБАВЛЕНИЕ КНИГИ ===")

        title = input("Название: ")
        
        authors_input = input("Авторы (через запятую): ")
        authors = [author.strip() for author in authors_input.split(",")]

        while True:
            try:
                year = int(input("Год издания: "))
                break
            except ValueError:
                print("✗ Ошибка: введите число!")

        genres_input = input("Жанры (через запятую): ")
        genres = [genre.strip() for genre in genres_input.split(",")]

        print("\nСтатус:")
        print("1. Не прочитана (not_read)")
        print("2. Читаю (reading)")
        print("3. Прочитана (finished)")
        choice = input("Выберите статус (1-3, Enter = не прочитана): ").strip()
        
        status_map = {"1": "not_read", "2": "reading", "3": "finished"}
        status = status_map.get(choice, "not_read")

        try:
            book = self.library.add_book(title, authors, year, genres, status)
            print(f"\n✓ Книга '{book.title}' успешно добавлена! (ID: {book.id})")
        except ValueError as e:
            print(f"\n✗ Ошибка: {e}")

    def show_all_books(self) -> None:
        """
        Показывает все книги в библиотеке.
        """
        print("\n=== ВСЕ КНИГИ ===")
        
        books = self.library.get_all_books()
        
        if not books:
            print("Библиотека пуста.")
            return
        
        print(f"\nВсего книг: {len(books)}\n")
        
        for i, book in enumerate(books, start=1):
            print(f"{i}. {book}")
            print(f"   ID: {book.id}")
            print()

    def find_book_by_id_interactive(self) -> None:
        """
        Интерактивный поиск книги по ID.
        """
        print("\n=== ПОИСК КНИГИ ПО ID ===")
        
        while True:
            try:
                book_id = int(input("Введите ID книги: "))
                break
            except ValueError:
                print("✗ Ошибка: введите число!")
        
        book = self.library.get_book_by_id(book_id)
        
        if book:
            print(f"\n✓ Найдена книга:")
            print(f"\n{book}")
            print(f"ID: {book.id}")
        else:
            print(f"\n✗ Книга с ID {book_id} не найдена.")

    def update_status_interactive(self) -> None:
        """
        Интерактивное изменение статуса прочтения книги.
        """
        print("\n=== ИЗМЕНЕНИЕ СТАТУСА ===")
        
        while True:
            try:
                book_id = int(input("Введите ID книги: "))
                break
            except ValueError:
                print("✗ Ошибка: введите число!")
        
        book = self.library.get_book_by_id(book_id)
        if not book:
            print(f"\n✗ Книга с ID {book_id} не найдена.")
            return
        
        status_display = {
            "not_read": "Не прочитана",
            "reading": "Читаю",
            "finished": "Прочитана"
        }
        
        print(f"\nКнига: {book.title}")
        print(f"Текущий статус: {status_display[book.status]}")
        
        print("\nНовый статус:")
        print("1. Не прочитана (not_read)")
        print("2. Читаю (reading)")
        print("3. Прочитана (finished)")
        choice = input("Выберите статус (1-3): ")
        
        status_map = {"1": "not_read", "2": "reading", "3": "finished"}
        new_status = status_map.get(choice)
        
        if not new_status:
            print("\n✗ Неверный выбор.")
            return
        
        try:
            if self.library.update_book_status(book_id, new_status):
                print(f"\n✓ Статус обновлён на '{status_display[new_status]}'")
        except ValueError as e:
            print(f"\n✗ Ошибка: {e}")

    def delete_book_interactive(self) -> None:
        """
        Интерактивное удаление книги.
        """
        print("\n=== УДАЛЕНИЕ КНИГИ ===")
        
        while True:
            try:
                book_id = int(input("Введите ID книги: "))
                break
            except ValueError:
                print("✗ Ошибка: введите число!")
        
        book = self.library.get_book_by_id(book_id)
        if not book:
            print(f"\n✗ Книга с ID {book_id} не найдена.")
            return
        
        print(f"\nБудет удалена:")
        print(f"{book}")
        print(f"ID: {book.id}")
        
        confirm = input("\nУдалить? (да/нет): ").lower().strip()
        
        if confirm in ["да", "yes", "y", "д"]:
            if self.library.delete_book(book_id):
                print(f"\n✓ Книга '{book.title}' удалена.")
        else:
            print("\n✗ Удаление отменено.")

    def filter_books_interactive(self) -> None:
        """
        Интерактивная фильтрация книг по различным критериям.
        """
        print("\n=== ФИЛЬТРАЦИЯ КНИГ ===")
        print("1. По статусу")
        print("2. По жанру")
        print("3. По автору")
        print("4. По году")
        print("5. Назад")
        
        choice = input("\nВыберите фильтр (1-5): ")
        
        if choice == "1":
            print("\nСтатус:")
            print("1. Не прочитана (not_read)")
            print("2. Читаю (reading)")
            print("3. Прочитана (finished)")
            status_choice = input("Выберите статус (1-3): ")
            
            status_map = {"1": "not_read", "2": "reading", "3": "finished"}
            status = status_map.get(status_choice)
            
            if status:
                books = self.library.filter_books(status=status)
                self._display_filtered_books(books, f"статусу '{status}'")
            else:
                print("\n✗ Неверный выбор.")
                
        elif choice == "2":
            genre = input("\nВведите жанр: ").strip()
            if genre:
                books = self.library.filter_books(genre=genre)
                self._display_filtered_books(books, f"жанру '{genre}'")
                
        elif choice == "3":
            author = input("\nВведите автора (или часть имени): ").strip()
            if author:
                books = self.library.filter_books(author=author)
                self._display_filtered_books(books, f"автору '{author}'")
                
        elif choice == "4":
            while True:
                try:
                    year = int(input("\nВведите год: "))
                    books = self.library.filter_books(year=year)
                    self._display_filtered_books(books, f"году {year}")
                    break
                except ValueError:
                    print("✗ Ошибка: введите число!")
                    
        elif choice == "5":
            return
        else:
            print("\n✗ Неверный выбор.")

    def search_books_interactive(self) -> None:
        """
        Интерактивный поиск книг по названию.
        """
        print("\n=== ПОИСК ПО НАЗВАНИЮ ===")
        
        query = input("Введите поисковый запрос: ").strip()
        
        if not query:
            print("\n✗ Поисковый запрос не может быть пустым.")
            return
        
        books = self.library.search_book(query)
        
        if not books:
            print(f"\n✗ Книги с запросом '{query}' не найдены.")
            return
        
        print(f"\n✓ Найдено книг: {len(books)}\n")
        
        for i, book in enumerate(books, start=1):
            print(f"{i}. {book}")
            print(f"   ID: {book.id}")
            print()

    def _display_filtered_books(self, books: list, filter_description: str) -> None:
        """
        Вспомогательный метод для отображения отфильтрованных книг.
        
        Args:
            books: Список книг для отображения
            filter_description: Описание примененного фильтра
        """
        if not books:
            print(f"\n✗ Книги по {filter_description} не найдены.")
            return
        
        print(f"\n✓ Найдено книг по {filter_description}: {len(books)}\n")
        
        for i, book in enumerate(books, start=1):
            print(f"{i}. {book}")
            print(f"   ID: {book.id}")
            print()