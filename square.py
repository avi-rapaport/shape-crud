from shape import Shape


class Square(Shape):
    def __init__(self, id, side):
        Shape.validate_values(id, side)
        super().__init__(id, "Square")
        self.side = side

    def input_updates(self):
        data = super().base_input_updates()
        side_input = input("enter new side: ")

        if side_input:
            data["side"] = float(side_input)

        return data

    def get_area(self):
        return self.side**2

    def get_perimeter(self):
        return self.side * 4
