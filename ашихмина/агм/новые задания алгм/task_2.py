class Person:
    """Человек с именем и возрастом."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        """Возвращает приветствие: Я Анна, мне 19 лет."""
        return f"Я {self.name}, мне {self.age} лет"


class Student(Person):
    """Студент: добавляет группу и дополняет базовое приветствие."""

    def __init__(self, name, age, group):
        super().__init__(name, age)  # инициализация базовой части
        self.group = group  # собственный атрибут

    def introduce(self):
        """Дополняет базовое приветствие через super()."""
        return super().introduce() + f", я учусь в группе {self.group}"


anna = Person("Анна", 19)
student = Student("Смирнов", 20, "ИС-31")

print(anna.introduce())  # Я Анна, мне 19 лет
print(student.introduce())  # Я Смирнов, мне 20 лет, я учусь в группе ИС-31

print(isinstance(student, Person))  # True — студент является человеком
print(isinstance(anna, Person))  # True — Анна является человеком
