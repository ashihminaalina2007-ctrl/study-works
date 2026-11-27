class Animal:
    """Базовый класс животного."""

    def __init__(self, name):
        self.name = name

    def speak(self):
        """Возвращает звук животного."""
        return "Какой-то звук"

    def info(self):
        """Возвращает имя и звук животного."""
        return f"{self.name}: {self.speak()}"


class Dog(Animal):
    """Производный класс: добавляет породу и переопределяет speak()."""

    def __init__(self, name, breed):
        super().__init__(name)  # инициализация базовой части
        self.breed = breed  # собственный атрибут

    def speak(self):
        return "Гав!"


class Cat(Animal):
    """Производный класс: не определяет свой __init__, наследует базовый."""

    def speak(self):
        return "Мяу!"


class Cow(Animal):
    """Производный класс: добавляет породу и переопределяет speak()."""

    def __init__(self, name, breed):
        super().__init__(name)  # инициализация базовой части
        self.breed = breed  # собственный атрибут

    def speak(self):
        return "Му!"


zoo = [Dog("Рекс", "овчарка"), Cat("Мурка"), Cow("Зорька", "коровник")]

for animal in zoo:
    print(animal.info())  # Рекс: Гав! / Мурка: Мяу! / Зорька: Му!

print(isinstance(zoo[0], Animal))  # True — Рекс является животным
print(issubclass(Cat, Animal))  # True — Cat является наследником Animal
