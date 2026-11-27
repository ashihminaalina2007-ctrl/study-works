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


class AnimalShelter:
    """Контейнер для смешанных списков объектов иерархии животных."""

    def __init__(self):
        self.__animals = []

    def add(self, animal):
        self.__animals.append(animal)

    def all(self):
        return list(self.__animals)

    def speak_all(self):
        for animal in self.__animals:
            print(animal.speak())


shelter = AnimalShelter()
shelter.add(Dog("Рекс", "овчарка"))
shelter.add(Cat("Мурка"))
shelter.add(Cow("Зорька", "коровник"))

for animal in shelter.all():
    print(animal.info())

shelter.speak_all()
