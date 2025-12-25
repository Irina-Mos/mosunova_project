class Airplane:
    def __init__(self, type, num_of_passengers):
        self.type = type
        self.num_of_passengers = num_of_passengers

    def __eq__(self, other):
        return self.type == other.type

    def __add__(self, other):
        return self.num_of_passengers + other.num_of_passengers

    def __sub__(self, other):
        return self.num_of_passengers - other.num_of_passengers

    def __iadd__(self, other):
        self.num_of_passengers += other
        return self

    def __isub__(self, other):
        self.num_of_passengers -= other
        return self

    def __gt__(self, other):
        return self.num_of_passengers > other.num_of_passengers
    def __lt__(self, other):
        return self.num_of_passengers < other.num_of_passengers
    def __ge__(self, other):
        return self.num_of_passengers >= other.num_of_passengers
    def __le__(self, other):
        return self.num_of_passengers <= other.num_of_passengers

air_1 = Airplane('NL', 234)
air_2 = Airplane('NL', 455)

print(air_1.__eq__(air_2))
air_1.__iadd__(10)
print(air_1.__dict__)
print(air_1.__ge__(air_2))
