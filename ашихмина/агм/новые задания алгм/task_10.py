class Rectangle:
    """Прямоугольник."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Square(Rectangle):
    """Квадрат — частный случай прямоугольника."""

    def __init__(self, side):
        # квадрат — прямоугольник со сторонами равными,
        # поэтому переиспользуем инициализатор Rectangle через super()
        super().__init__(side, side)


square = Square(5)
print(square.area())  # 25 — метод унаследован
print(square.perimeter())  # 20 — метод унаследован
print(isinstance(square, Rectangle))  # True — квадрат является прямоугольником
