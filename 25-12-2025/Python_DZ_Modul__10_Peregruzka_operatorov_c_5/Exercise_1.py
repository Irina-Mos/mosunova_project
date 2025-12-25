class Circle:
    def __init__(self, radius):
        self.radius = radius

    def get_circle_info(self):
        return f'Circle radius is {self.radius}'

    def __eq__(self, other):
        return self.radius == other.radius

    def __gt__(self, other):
        return self.radius > other.radius
    def __lt__(self, other):
        return self.radius < other.radius
    def __ge__(self, other):
        return self.radius >= other.radius
    def __le__(self, other):
        return self.radius <= other.radius

    def __add__(self, other):
        return self.radius + other
    def __sub__(self, other):
        return self.radius - other
    def __iadd__(self, other):
        self.radius += other
        return self
    def __isub__(self, other):
        self.radius -= other
        return self

cirk = Circle(3)
cirk_2 = Circle(2)
cirk_4 = Circle(4)
rad = 1
print(cirk.__add__(3))
print(cirk.__eq__(cirk_2))
print(cirk.__gt__(cirk_2))
cirk_3 = cirk.__sub__(rad)
# print(cirk_3.get_circle_info())
cirk_4 = cirk_4.__iadd__(3)
print(cirk_4.get_circle_info())