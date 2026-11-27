class Employee:
    """Базовый класс сотрудника: оклад и доход."""

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def income(self):
        """Доход сотрудника равен окладу."""
        return self.salary

    def info(self):
        """Возвращает строку о доходе сотрудника."""
        return f"{self.name}: доход {self.income():.0f} руб."


class Manager(Employee):
    """Руководитель: оклад плюс бонус."""

    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)  # базовая часть
        self.bonus = bonus

    def income(self):
        # расширение базового расчёта через super()
        return super().income() + self.bonus


class Developer(Employee):
    """Разработчик: надбавка за уровень."""

    def __init__(self, name, salary, level):
        super().__init__(name, salary)
        self.level = level

    def income(self):
        k = {1: 1.0, 2: 1.2, 3: 1.5}.get(self.level, 1.0)
        return self.salary * k


class Intern(Employee):
    """Стажёр: почасовая оплата."""

    def __init__(self, name, hourly_rate, hours):
        super().__init__(name, 0)  # базовая часть: стажёр стажируется
        self.hourly_rate = hourly_rate
        self.hours = hours

    def income(self):
        return self.hourly_rate * self.hours


staff = [
    Manager("Анна", 80000, 15000),
    Developer("Борис", 70000, 3),
    Intern("Виктор", 500, 40),
    Employee("Галина", 60000),
]

for person in staff:
    print(person.info())

total_income = sum(e.income() for e in staff)
print(f"Суммарный доход команды: {total_income}")
