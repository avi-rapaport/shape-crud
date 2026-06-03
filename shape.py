class Shape:
    def __init__(self, id, type):
        self.id = id
        self.type = type

    @staticmethod
    def validate_values(*args):
        for value in args:
            if not isinstance(value, (int, float)):
                raise TypeError("Value must be an integer or float")
            if value <= 0:
                raise ValueError("Value must be greater than 0")

    def base_input_updates(self):
        data = {}
        id_input = input("enter new id: ")
        if id_input:
            data["id"] = int(id_input)
        return data

    def shape_update(self, **new_data):
        for key, value in new_data.items():
            if hasattr(self, key):
                setattr(self, key, value)
        return f"{self.type} {self.id} updated successfully."

    def get_area(self):
        pass

    def get_perimeter(self):
        pass

    def to_dict(self):
        shape_dict = self.__dict__.copy()
        shape_dict["area"] = self.get_area()
        shape_dict["perimeter"] = self.get_perimeter()
        return shape_dict

    def __str__(self):
        return f"{self.type} (ID: {self.id}) - { {k:v for k,v in self.__dict__.items() if k not in ['id', 'type']} } | Area: {self.get_area()} | Perimeter: {self.get_perimeter()}"
