import math


class Shape:
    """Базовый класс фигуры."""

    def __init__(self, name):
        self.name = name

    def area(self):
        """Площадь фигуры по умолчанию — 0.0."""
        return 0.0


class Rectangle(Shape):
    """Прямоугольник: площадь — произведение сторон."""

    def __init__(self, name, width, height):
        super().__init__(name)  # инициализация базовой части
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    """Круг: площадь — pi * r^2."""

    def __init__(self, name, radius):
        super().__init__(name)
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


figures = [
    Rectangle("Прямоугольник", 5, 4),
    Rectangle("Прямоугольник", 2, 2),
    Circle("Круг", 3),
    Circle("Круг", 5),
]

for f in sorted(figures, key=lambda f: f.area()):
    print(f.name, f.area())
