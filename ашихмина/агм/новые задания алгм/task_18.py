class LibraryItem:
    """Базовый класс материала библиотеки."""

    def __init__(self, title, year):
        self.title = title
        self.year = year

    def describe(self):
        """Возвращает: Война и мир (1869)."""
        return f"{self.title} ({self.year})"


class Book(LibraryItem):
    """Книга: добавляет автора и число страниц."""

    def __init__(self, title, author, pages, year):
        super().__init__(title, year)  # инициализация базовой части
        self.author = author
        self.pages = pages

    def describe(self):
        """Дополняет базовое описание через super()."""
        return super().describe() + f" — {self.author}, {self.pages} с."


class Magazine(LibraryItem):
    """Журнал: добавляет номер и месяц."""

    def __init__(self, title, issue, month, year):
        super().__init__(title, year)
        self.issue = issue
        self.month = month

    def describe(self):
        """Дополняет базовое описание через super()."""
        return super().describe() + f" — журнал №{self.issue} ({self.month})"


class Library:
    """Контейнер для материалов библиотеки."""

    def __init__(self):
        self.__items = []

    def add_item(self, item):
        if not isinstance(item, LibraryItem):
            raise TypeError("Можно добавлять только материалы библиотеки")
        self.__items.append(item)

    def show_all(self):
        for item in self.__items:
            print(item.describe())

    def count_by_class(self, cls):
        return sum(1 for item in self.__items if isinstance(item, cls))


lib = Library()
lib.add_item(Book("Война и мир", "Л. Н. Толстой", 1274, 1869))
lib.add_item(Book("Мёртвые души", "Н. В. Гоголь", 352, 1842))
lib.add_item(Book("Преступление и наказание", "Ф. М. Достоевский", 671, 1866))
lib.add_item(Magazine("Технологии", 5, "Март", 2026))
lib.add_item(Magazine("Наука", 2, "Февраль", 2026))

lib.show_all()
print("Количество книг:", lib.count_by_class(Book))

try:
    lib.add_item("не книга")
except TypeError as e:
    print("TypeError:", e)
