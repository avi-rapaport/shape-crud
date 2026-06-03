from shape import Shape


class Rectangle(Shape):
    def __init__(self, id, width, height):
        Shape.validate_values(id, width, height)
        super().__init__(id, type="Rectangle")
        self.width = width
        self.height = height

    def input_updates(self):
        data = super().base_input_updates()
        width_input = input("enter new width:")
        height_input = input("enter new height:")

        if width_input:
            data["width"] = float(width_input)
        if height_input:
            data["height"] = float(height_input)

        return data

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * (self.width + self.height)
