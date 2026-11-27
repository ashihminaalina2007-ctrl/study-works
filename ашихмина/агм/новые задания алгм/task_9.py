import math


class Point2D:
    """Точка на плоскости."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_to(self, other):
        """Расстояние между точками."""
        return math.sqrt((other.x - self.x) ** 2 + (other.y - self.y) ** 2)

    def __str__(self):
        return f"Point ({self.x}; {self.y})"


class Point3D(Point2D):
    """Точка в трёхмерном пространстве: добавляет координату Z."""

    def __init__(self, x, y, z):
        super().__init__(x, y)  # инициализация базовой части
        self.z = z

    def distance_to(self, other):
        """Расстояние в трёхмерном пространстве."""
        return math.sqrt(
            (other.x - self.x) ** 2
            + (other.y - self.y) ** 2
            + (other.z - self.z) ** 2
        )

    def __str__(self):
        # дополняем базовую строку через super()
        return super().__str__() + f", {self.z}"


p1 = Point2D(0, 0)
p2 = Point2D(3, 4)
print(p1.distance_to(p2))  # 5.0
print(p1)  # Point (0; 0)

p3 = Point3D(0, 0, 0)
p4 = Point3D(3, 4, 12)
print(p3.distance_to(p4))  # 13.0
print(p3)  # Point (0; 0, 0)
