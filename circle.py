import math
from shape import Shape


class Circle(Shape):
    def __init__(self, id, radius):
        Shape.validate_values(id, radius)
        super().__init__(id, "Circle")
        self.radius = radius

    def input_updates(self):
        data = super().base_input_updates()
        radius_input = input("enter new radius: ")

        if radius_input:
            data["radius"] = float(radius_input)

        return data

    def get_area(self):
        return round(math.pi * (self.radius**2), 2)

    def get_perimeter(self):
        return round(2 * math.pi * self.radius, 2)
