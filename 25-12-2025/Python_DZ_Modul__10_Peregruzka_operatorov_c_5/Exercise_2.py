class Complex:
    def __init__(self, realpart, imagpart):
        self.realpart = realpart
        self.imagpart = imagpart

    def __add__(self, other):
        return Complex(self.realpart + other.realpart, self.imagpart + other.imagpart)

    def __sub__(self, other):
        return Complex(self.realpart - other.realpart, self.imagpart - other.imagpart)

    def __mul__(self, other):
        return Complex(self.realpart * other.realpart - self.imagpart * other.imagpart, self.imagpart * other.realpart + self.realpart * other.imagpart)

    def __truediv__(self, other):
        return Complex((self.realpart * other.realpart + self.imagpart * other.imagpart) / (other.realpart ** 2 + other.imagpart ** 2), (self.imagpart * other.realpart - self.realpart * other.imagpart)/(other.realpart ** 2 + other.imagpart ** 2))


comp_1 = Complex(realpart=2, imagpart=3)
comp_2 = Complex(realpart=4, imagpart=5)
print(comp_1.__add__(comp_2).__dict__)
print(comp_1.__sub__(comp_2).__dict__)
print(comp_1.__mul__(comp_2).__dict__)
print(comp_1.__truediv__(comp_2).__dict__)


