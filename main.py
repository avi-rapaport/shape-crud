from rectangle import Rectangle
from square import Square
from triangle import Triangle
from circle import Circle
from hexagon import Hexagon
from shape_manager import ShapeManager


def main_menu():
    print("""1. add shape
2. show all shapes 
3. update shape
4. delete shape
5. exit""")


def shapes_menu():
    print("""
1.Rectangle
2.Square
3.Triangle
4.Circle
5.Hexagon
0.Exit""")


def get_menu_choice():
    while True:
        print("please choose one of the following options:")
        try:
            choice = int(input())
            if 1 <= choice <= 5:
                return choice
            print("please enter numbers between 1 - 5")
        except ValueError:
            print("please enter numbers only!")


def get_shapes_choice():
    while True:
        print("please enter the number of shape you want to create:")
        try:
            choice = int(input())
            if 0 <= choice <= 5:
                return choice
            print("please enter numbers between 0 - 5")
        except ValueError:
            print("please enter numbers only!")


def get_user_input(message):
    while True:
        try:
            num = int(input(message))
            if num <= 0:
                raise ValueError
            return num
        except ValueError:
            print()


def main():
    manager = ShapeManager()

    while True:
        main_menu()
        menu_choice = get_menu_choice()

        if menu_choice == 1:
            while True:
                shapes_menu()
                shape_choice = get_shapes_choice()

                if shape_choice == 1:
                    id = get_user_input("enter shape id: ")
                    width = get_user_input("enter rectangle width: ")
                    height = get_user_input("enter rectangle height: ")
                    shape = Rectangle(id, width, height)
                    manager.create_shape(shape)
                    print()
                    print(shape)

                elif shape_choice == 2:
                    id = get_user_input("enter shape id: ")
                    side = get_user_input("enter square side: ")
                    shape = Square(id, side)
                    manager.create_shape(shape)
                    print()
                    print(shape)

                elif shape_choice == 3:
                    id = get_user_input("enter shape id: ")
                    base = get_user_input("enter triangle base: ")
                    height = get_user_input("enter triangle height: ")
                    side_a = get_user_input("enter triangle side a: ")
                    side_b = get_user_input("enter triangle side a: ")
                    side_c = get_user_input("enter triangle side a: ")
                    shape = Triangle(id, base, height, side_a, side_b, side_c)
                    manager.create_shape(shape)
                    print()
                    print(repr(shape))

                elif shape_choice == 4:
                    id = get_user_input("enter shape id: ")
                    radius = get_user_input("enter circle radius: ")
                    shape = Circle(id, radius)
                    manager.create_shape(shape)
                    print()
                    print(shape)

                elif shape_choice == 5:
                    id = get_user_input("enter shape id: ")
                    side = get_user_input("enter hexagon side: ")
                    shape = Hexagon(id, side)
                    manager.create_shape(shape)
                    print()
                    print(shape)

                elif shape_choice == 0:
                    manager.save_to_json()
                    break

        elif menu_choice == 2:
            print(
                "\n----------------------------- All Shapes ----------------------------"
            )
            manager.get_all_shapes()
            print()

        elif menu_choice == 3:
            id = get_user_input("enter shape id: ")
            manager.update_shape(id)

        elif menu_choice == 4:
            id = get_user_input("enter shape id to delete: ")
            manager.delete_shape(id)

        elif menu_choice == 5:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
