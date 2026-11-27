class Product:
    """Базовый класс товара."""

    def __init__(self, name, price):
        self.name = name
        self.price = price


class DiscountedProduct(Product):
    """Вариант с ошибкой: пропущен super().__init__()."""

    def __init__(self, name, price, discount):
        self.discount = discount  # ОШИБКА: базовая часть не инициализирована

    def info(self):
        return f"{self.name}: {self.price} (скидка {self.discount})"


discounted = DiscountedProduct("Книга", 500, 100)

try:
    print(discounted.name)  # AttributeError: ... нет атрибута 'name'
except AttributeError as e:
    print("AttributeError:", e)

print("--- Исправление: super().__init__() первой строкой ---")


class DiscountedProduct(Product):
    """Исправленный вариант: базовый инициализатор вызывается через super()."""

    def __init__(self, name, price, discount):
        super().__init__(name, price)  # базовая часть
        self.discount = discount  # собственный атрибут

    def info(self):
        return f"{self.name}: {self.price} (скидка {self.discount})"


discounted = DiscountedProduct("Книга", 500, 100)
print(discounted.info())
