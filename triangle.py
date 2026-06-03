from shape import Shape


class Triangle(Shape):
    def __init__(self, id, base, height, side_a, side_b, side_c):
        Shape.validate_values(id, base, height, side_a, side_b, side_c)
        super().__init__(id, "Triangle")
        self.base = base
        self.height = height
        self.side_a = side_a
        self.side_b = side_b
        self.side_c = side_c

    def input_updates(self):
        data = super().base_input_updates()

        base_input = input("enter new base: ")
        height_input = input("enter new height: ")
        side_a_input = input("enter new side a: ")
        side_b_input = input("enter new side b: ")
        side_c_input = input("enter new side c: ")

        if base_input:
            data["base"] = float(base_input)
        if height_input:
            data["height"] = float(height_input)
        if side_a_input:
            data["side_a"] = float(side_a_input)
        if side_b_input:
            data["side_b"] = float(side_b_input)
        if side_c_input:
            data["side_c"] = float(side_c_input)

        return data

    def get_area(self):
        return (self.base * self.height) / 2

    def get_perimeter(self):
        return self.side_a + self.side_b + self.side_c
