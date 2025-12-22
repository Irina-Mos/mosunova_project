import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        s = self.radius * self.radius * math.pi
        return s

    def circum_len(self):
        l = 2 * self.radius * math.pi
        return l

    def get_circle_info(self):
        print(f'Radius of circle: {self.radius}')
        print(f'Area of circle: {self.area()}')
        print(f'Circumference length: {self.circum_len()}')


class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        s = self.side * self.side
        return s

    def perimeter(self):
        p = 4 * self.side
        return p

    def get_square_info(self):
        print(f'Side of square: {self.side}')
        print(f'Area of square: {self.area()}')
        print(f'Perimeter of square: {self.perimeter()}')


class InscribedCircle(Circle, Square):
    def __init__(self, side):
        radius = side / 2
        Square.__init__(self, side)
        Circle.__init__(self, radius)

    def get_inscribed_circle_info(self):
        print(f'Radius of circle: {self.radius}')


krug = InscribedCircle(2)
krug.get_inscribed_circle_info()
krug.get_circle_info()
krug.get_square_info()
