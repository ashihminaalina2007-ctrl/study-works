class Vehicle:
    """Базовый класс транспорта."""

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def describe(self):
        """Базовое описание транспорта."""
        return f"Транспорт: {self.brand} {self.model}"


class Car(Vehicle):
    """Производный класс: добавляет число дверей."""

    def __init__(self, brand, model, doors):
        super().__init__(brand, model)  # инициализация базовой части
        self.doors = doors

    def describe(self):
        # дополняем базовую строку через super()
        return super().describe() + f", {self.doors} дверей"


class Bicycle(Vehicle):
    """Производный класс: добавляет тип рамы."""

    def __init__(self, brand, model, frame_type):
        super().__init__(brand, model)
        self.frame_type = frame_type

    def describe(self):
        return super().describe() + f", рама {self.frame_type}"


vehicles = [
    Car("Lada", "Vesta", 4),
    Car("Toyota", "Corolla", 2),
    Bicycle("Giant", "Defy", "алюминий"),
    Bicycle("Scott", "Addict", "карбон"),
]

for v in vehicles:
    print(v.describe())
