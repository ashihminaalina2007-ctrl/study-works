class Person:
    """Человек с именем."""

    def __init__(self, name):
        self.name = name

    def introduce(self):
        """Возвращает: Я Анна."""
        return f"Я {self.name}"


class Employee(Person):
    """Сотрудник: добавляет зарплату и дополняет приветствие."""

    def __init__(self, name, salary):
        super().__init__(name)  # инициализация базовой части
        self.salary = salary

    def introduce(self):
        """Дополняет базовое приветствие через super()."""
        return super().introduce() + f", я работаю и получаю {self.salary}"


class Manager(Employee):
    """Менеджер: добавляет отдел и дополняет приветствие ещё сильнее."""

    def __init__(self, name, salary, department):
        super().__init__(name, salary)  # инициализация базовой части
        self.department = department

    def introduce(self):
        """Дополняет приветствие через super() и добавляет отдел."""
        return super().introduce() + f", я работаю в отделе {self.department}"


person = Person("Анна")
employee = Employee("Анна", 80000)
manager = Manager("Анна", 90000, "ИС-31")

print(person.introduce())  # Я Анна
print(employee.introduce())  # Я Анна, я работаю и получаю 80000
print(manager.introduce())  # Я Анна, я работаю и получаю 90000, я работаю в отделе ИС-31

print(Manager.__mro__)
print(isinstance(manager, Person))  # True
print(issubclass(Manager, Person))  # True
