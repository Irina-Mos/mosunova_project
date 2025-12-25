class Flat:
    def __init__(self, area, price_per_unit):
        self.area = area
        self.price_per_unit = price_per_unit

    def __eq__(self, other):
        return self.area == other.area

    def __ne__(self, other):
        return self.area != other.area

    def __gt__(self, other):
        return self.area * self.price_per_unit > other.area * other.price_per_unit

    def __lt__(self, other):
        return self.area * self.price_per_unit < other.area * other.price_per_unit

    def __le__(self, other):
        return self.area * self.price_per_unit <= other.area * other.price_per_unit

    def __ge__(self, other):
        return self.area * self.price_per_unit >= other.area * other.price_per_unit


flat_1 = Flat(area=32, price_per_unit=80)
flat_2 = Flat(area=34, price_per_unit=70)

print(flat_1.__eq__(flat_2))
print(flat_1.__ne__(flat_2))
print(flat_1.__gt__(flat_2))
print(flat_1.__lt__(flat_2))