#polygon area calculator using inheritance method
class Polygon:
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height
class Triangle(Polygon):
    def __init__(self, base, height):
        super().__init__(base, height)
triangle = Triangle(10, 5)
print("Area of the triangle:", triangle.area())
