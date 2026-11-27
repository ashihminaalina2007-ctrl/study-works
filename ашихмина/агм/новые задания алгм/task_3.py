class Animal:
    """Базовый класс животного."""

    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Какой-то звук"


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def speak(self):
        return "Гав!"


class Cat(Animal):
    def speak(self):
        return "Мяу!"


class Person:
    """Человек с именем и возрастом."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"Я {self.name}, мне {self.age} лет"


class Student(Person):
    def __init__(self, name, age, group):
        super().__init__(name, age)
        self.group = group

    def introduce(self):
        return super().introduce() + f", я учусь в группе {self.group}"


student = Student("Смирнов", 20, "ИС-31")
dog = Dog("Рекс", "овчарка")

print(issubclass(Dog, Animal))  # True — Dog наследник Animal
print(issubclass(Student, Person))  # True — Student наследник Person
print(issubclass(Person, Dog))  # False — не всё является животным
print(isinstance(student, Person))  # True
print(isinstance("текст", Person))  # False — строка не является Person

print(Dog.__bases__)  # (<class 'Animal'>,) — непосредственный базовый класс
print(Student.__bases__)  # (<class 'Person'>,)
print(Person.__bases__)  # (<class 'object'>,) — без скобок — общий корень object
