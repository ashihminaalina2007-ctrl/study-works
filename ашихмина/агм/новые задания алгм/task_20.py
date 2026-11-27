class Animal:
    """Базовый класс животного."""

    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Какой-то звук"

    def info(self):
        return f"{self.name}: {self.speak()}"


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def speak(self):
        return "Гав!"


class Cat(Animal):
    def speak(self):
        return "Мяу!"


class Cow(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def speak(self):
        return "Му!"


factory = {"dog": Dog, "cat": Cat, "cow": Cow}

specs = [
    ("dog", "Рекс", "овчарка"),
    ("cat", "Мурка"),
    ("cow", "Зорька", "коровник"),
]

animals = []
for spec in specs:
    code, args = spec[0], spec[1:]
    animals.append(factory[code](*args))  # класс из словаря — как функция

for animal in animals:
    print(animal.info())

counts = {}
for animal in animals:
    for cls in (Dog, Cat, Cow):
        if isinstance(animal, cls):
            key = cls.__name__
            counts[key] = counts.get(key, 0) + 1
            break

print(counts)  # {'Dog': 1, 'Cat': 1, 'Cow': 1}
