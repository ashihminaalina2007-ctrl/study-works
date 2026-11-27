class Device:
    """Базовый класс устройства."""

    vendor = "Unknown"  # атрибут класса

    def turn_on(self):
        """Включает устройство."""
        return "Включено"


class Laptop(Device):
    """Производный класс: добавляет компиляцию."""

    def compile(self):
        """Компилирует код."""
        return "Компиляция..."


laptop = Laptop()

print(hasattr(laptop, "turn_on"))  # True — метод унаследован
print(hasattr(laptop, "compile"))  # True — свой метод
print(hasattr(laptop, "vendor"))  # True — атрибут класса унаследован
print(isinstance(laptop, object))  # True — у любого объекта есть object

print(Device.turn_on(laptop))  # метод базового класса, объект-наследник как self
print(laptop.turn_on())  # то же самое, но через поиск по цепочке наследования
