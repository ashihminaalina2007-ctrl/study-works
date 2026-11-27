import math


class Shape:
    """Базовый класс фигуры."""

    def __init__(self, name):
        self.name = name

    def area(self):
        return 0.0


class Rectangle(Shape):
    """Прямоугольник: площадь — произведение сторон."""

    def __init__(self, name, width, height):
        super().__init__(name)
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
    Rectangle("Прямоугольник", 6, 6),
    Circle("Круг", 1),
]

for f in sorted(figures, key=lambda f: f.area(), reverse=True):
    print(f.name, f.area())

total_area = sum(f.area() for f in figures)
biggest = max(figures, key=lambda f: f.area())
circles = [f for f in figures if isinstance(f, Circle)]
rectangles = [f for f in figures if isinstance(f, Rectangle)]

print(f"Суммарная площадь: {total_area}")
print(f"Самая большая фигура: {biggest.name}, {biggest.area()}")
print(f"Количество кругов: {len(circles)}")
print(f"Количество прямоугольников: {len(rectangles)}")
