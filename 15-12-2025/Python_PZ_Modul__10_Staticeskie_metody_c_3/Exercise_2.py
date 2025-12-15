import math
class Square:
    square_counter = 0

    def __init__(self):
        Square.square_counter += 1

    @staticmethod
    def counter():
        return Square.square_counter

    @staticmethod
    def triangle_side_height(side: float, height: float):
        square_triangle = (side * height) / 2
        return square_triangle

    @staticmethod
    def triangle_sides_angle(side_1: float, side_2: float, angle: float):
        square_triangle = side_1 * side_2 * math.sin(angle)
        return square_triangle

    @staticmethod
    def right_angel_triangle(side_1: float, side_2: float):
        square_triangle = (side_1 * side_2) / 2
        return square_triangle

    @staticmethod
    def rectangle(side_1: float, side_2: float):
        square_rectangle = side_1 * side_2
        return square_rectangle

    @staticmethod
    def square(side: float):
        area_square = side * side
        return area_square

    @staticmethod
    def rhomb(side: float, height: float):
        square_rhomb = side * height
        return square_rhomb


kvad = Square()
treu = Square()
print(treu.right_angel_triangle(2, 3))
print(kvad.square(2))
print(Square.square_counter)
