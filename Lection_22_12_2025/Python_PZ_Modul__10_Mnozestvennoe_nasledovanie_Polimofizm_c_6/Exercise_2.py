class Wheel:
    def __init__(self, diameter: int, seasons:str):
        self.diameter = diameter
        self.seasons = seasons

    def get_wheel(self):
        print(f'Diameter: {self.diameter}')
        print(f'Seasons: {self.seasons}')


class Engine:
    def __init__(self, power: float, fuel_type:str):
        self.power = power
        self.fuel_type = fuel_type

    def get_engine(self):
        print(f'Power: {self.power}')
        print(f'Fuel type: {self.fuel_type}')


class Doors:
    def __init__(self, num_of_doors: int):
        self.num_of_doors = num_of_doors


    def get_doors(self):
        print(f'Number of doors: {self.num_of_doors}')


class Car(Wheel, Engine, Doors):
    def __init__(self, brand: str, model: str, wheel_diameter: int, wheel_seasons: str, engine_power: float, fuel_type: str, num_of_doors: int):
        self.brand = brand
        self.model = model
        Wheel.__init__(self, wheel_diameter, wheel_seasons)
        Engine.__init__(self, engine_power, fuel_type)
        Doors.__init__(self, num_of_doors)



    def get_car(self):
        print(f'Brand: {self.brand}')
        print(f'Model: {self.model}')
        self.get_wheel()
        self.get_engine()
        self.get_doors()

def Kia():
    kia = Car("Kia", "Rio", 16, "winter", 3.6, "Benz", 5)
    kia.get_car()

Kia()
