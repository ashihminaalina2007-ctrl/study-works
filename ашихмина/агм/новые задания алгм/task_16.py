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
        super().__init__(name, salary)
        self.bonus = bonus

    def income(self):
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
        super().__init__(name, 0)
        self.hourly_rate = hourly_rate
        self.hours = hours

    def income(self):
        return self.hourly_rate * self.hours


staff = [
    Manager("Анна", 80000, 15000),
    Developer("Борис", 70000, 3),
    Intern("Виктор", 500, 40),
    Employee("Галина", 60000),
    Manager("Дмитрий", 90000, 20000),
    Developer("Елена", 80000, 2),
]

total_income = sum(e.income() for e in staff)
best_employee = max(staff, key=lambda e: e.income())
average_income = total_income / len(staff)
above_average = [e for e in staff if e.income() > average_income]

for e in staff:
    print(e.info())

print(f"Суммарный фонд оплаты труда: {total_income}")
print(f"Самый высокооплачиваемый сотрудник: {best_employee.info()}")
print(f"Количество сотрудников выше среднего: {len(above_average)}")
