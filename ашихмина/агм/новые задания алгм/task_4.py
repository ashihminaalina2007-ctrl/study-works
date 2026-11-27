class Employee:
    """Базовый класс сотрудника: оклад."""

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def info(self):
        """Возвращает информацию об окладе сотрудника."""
        return f"{self.name}: оклад {self.salary}"


class Manager(Employee):
    """Производный класс: добавляет отдел."""

    def __init__(self, name, salary, department):
        super().__init__(name, salary)  # инициализация базовой части
        self.department = department  # собственный атрибут


manager = Manager("Анна", 80000, "ИС-31")

print(manager.info())  # Анна: оклад 80000 — метод унаследован без изменений
print(manager.name)
print(manager.salary)
print(manager.department)
