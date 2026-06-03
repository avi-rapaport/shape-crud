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

    def format_to_object(self, object):
        obj_copy = object.copy()
        shape_type = obj_copy.pop("type", None)

        if shape_type == "Rectangle":
            return Rectangle(**obj_copy)
        elif shape_type == "Square":
            return Square(**obj_copy)
        elif shape_type == "Triangle":
            return Triangle(**obj_copy)
        elif shape_type == "Circle":
            return Circle(**obj_copy)
        elif shape_type == "Hexagon":
            return Hexagon(**obj_copy)
        return None

    def load_from_json(self):
        with open("shapes.json", "r") as file:
            data = json.load(file)
            for object in data:
                object.pop("area", None)
                object.pop("perimeter", None)
                shape = self.format_to_object(object)
                if shape:
                    self.shapes.append(shape)

    def get_all_shapes(self):
        return self.shapes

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
