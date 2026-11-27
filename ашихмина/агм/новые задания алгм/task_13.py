class Greeter:
    """Простой приветливый."""

    def hello(self):
        """Возвращает приветствие."""
        return "Привет!"


class FormalGreeter(Greeter):
    """Формальный приветливый: дополняет базовое приветствие."""

    def hello(self):
        # дополняем базовую реализацию через super()
        return super().hello() + " Добрый день!"


fg = FormalGreeter()
print(fg.hello())  # Привет! Добрый день!

# Оба способа дают одинаковый результат:
result_super = fg.hello()
result_direct = Greeter.hello(fg) + " Добрый день!"
print(result_super)
print(result_direct)
print(result_super == result_direct)  # True — результаты совпадают
