class Human:
    def __init__(self):
        self.age = int
        self.height = int
        self.weight = int

    def enter_human (self, age, height, weight):
        self.age = age
        self.height = height
        self.weight = weight


    def enter_age(self, age):
        self.age = age

    def enter_height(self, height):
        self.height = height

    def enter_weight(self, weight):
        self.weight = weight


    def get_human_info(self):
        print(f'Age: {self.age}')
        print(f'Height: {self.height}')
        print(f'Weight: {self.weight}')

    def get_age(self):
        return self.age

    def get_height(self):
        return self.height

    def get_weight(self):
        return self.weight

class Builder(Human):
    def __init__(self):
        super().__init__()
        self.facility = ""
        self.address_of_facility = ""

    def enter_builder(self, age, height, weight, facility, address_of_facility):
        self.enter_human(age, height, weight)
        self.facility = facility
        self.address_of_facility = address_of_facility


    def enter_facility(self, facility):
        self.facility = facility

    def enter_address_of_facility(self, address_of_facility):
        self.address_of_facility = address_of_facility

    def get_builder_info(self):
        self.get_human_info()
        print(f'Facility: {self.facility}')
        print(f'Address Of Facility: {self.address_of_facility}')

    def get_facility(self):
        return self.facility

    def get_address_of_facility(self):
        return self.address_of_facility


class Sailor(Human):
    def __init__(self):
        super().__init__()
        self.ship = ""
        self.experience = ""


    def enter_sailor(self, age, height, weight, ship, experience):
        self.enter_human(age, height, weight)
        self.ship = ship
        self.experience = experience

    def enter_ship(self, ship):
        self.ship = ship

    def enter_experience(self, experience):
        self.experience = experience


    def get_sailor_info(self):
        self.get_human_info()
        print(f'Ship: {self.ship}')
        print(f'Experience: {self.experience}')

    def get_ship(self):
        return self.ship

    def get_experience(self):
        return self.experience

class Pilot(Human):
    def __init__(self):
        super().__init__()
        self.aircraft = ""
        self.number_of_flights = int

    def enter_pilot(self, age, height, weight, aircraft, number_of_flights):
        self.enter_human(age, height, weight)
        self.aircraft = aircraft
        self.number_of_flights = number_of_flights

    def enter_aircraft(self, aircraft):
        self.aircraft = aircraft

    def enter_number_of_flights(self, number_of_flights):
        self.number_of_flights = number_of_flights

    def get_sailor_info(self):
        self.get_human_info()
        print(f'Aircraft: {self.aircraft}')
        print(f'Number of Flights: {self.number_of_flights}')

    def get_aircraft(self):
        return self.aircraft

    def get_number_of_flights(self):
        return self.number_of_flights


def sj():
    sj = Sailor()
    sj.enter_sailor(20, 180, 86, "Rose", 5)
    sj.get_sailor_info()
    sj.enter_experience(6)
    sj.get_sailor_info()

sj()