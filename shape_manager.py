import json
from rectangle import Rectangle
from square import Square
from circle import Circle
from triangle import Triangle
from hexagon import Hexagon


class ShapeManager:
    def __init__(self):
        self.shapes = []
        self.load_from_json()

    def create_shape(self, shape):
        self.shapes.append(shape)
        self.save_to_json()

    def load_from_json(self):
        with open("shapes.json", "r") as file:
            data = json.load(file)

        for object in data:
            object.pop("area", None)
            object.pop("perimeter", None)

            if object["type"] == "Rectangle":
                object.pop("type")
                shape = Rectangle(**object)
                self.create_shape(shape)

            elif object["type"] == "Square":
                object.pop("type")
                shape = Square(**object)
                self.create_shape(shape)

            elif object["type"] == "Triangle":
                object.pop("type")
                shape = Triangle(**object)
                self.create_shape(shape)

            elif object["type"] == "Circle":
                object.pop("type")
                shape = Circle(**object)
                self.create_shape(shape)

            elif object["type"] == "Hexagon":
                object.pop("type")
                shape = Hexagon(**object)
                self.create_shape(shape)

    def get_all_shapes(self):
        with open("shapes.json", "r") as file:
            data = json.load(file)
        for shape in data:
            print(shape)

    def update_shape(self, shape_id):
        for object in self.shapes:
            if object.id == shape_id:
                print("shape found")
                user_inputs = object.input_updates()
                updated = object.shape_update(**user_inputs)
                print(updated)
                self.save_to_json()
                return

    def delete_shape(self, shape_id):
        for object in self.shapes:
            if object.id == shape_id:
                self.shapes.remove(object)
                print(f"Shape {shape_id} deleted successfully.")
                self.save_to_json()
                return

    def save_to_json(self):
        shapes_list = []
        for object in self.shapes:
            shapes_list.append(object.to_dict())

        with open("shapes.json", "w") as file:
            json.dump(shapes_list, file, indent=4)
