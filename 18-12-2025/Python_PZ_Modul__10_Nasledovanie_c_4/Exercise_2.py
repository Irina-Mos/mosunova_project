class Passport:
    def __init__(self):
        self.name = ""
        self.last_name = ""
        self.series = ""
        self.number = ""

    def enter_passport(self, name, last_name, series, number):
        self.name = name
        self.last_name = last_name
        self.series = series
        self.number = number

    def enter_name(self, name):
        self.name = name

    def enter_last_name(self, last_name):
        self.last_name = last_name

    def enter_series(self, series):
        self.series = series

    def enter_number(self, number):
        self.number = number

    def get_passport_info(self):
        print(f'Name: {self.name}')
        print(f'Last name: {self.last_name}')
        print(f'Series: {self.series}')
        print(f'Number: {self.number}')

    def get_name(self):
        return self.name

    def get_last_name(self):
        return self.last_name

    def get_series(self):
        return self.series

    def get_number(self):
        return self.number


class ForeignPassport(Passport):
    def __init__(self):
        super().__init__()
        self.visa = ""
        self.visa_number = ""

    def enter_foreign_passport(self, name, last_name, series, number, visa, visa_number):
        self.enter_passport(name, last_name, series, number)
        self.visa = visa
        self.visa_number = visa_number

    def enter_visa(self, visa):
        self.visa = visa

    def enter_visa_number(self, visa_number):
        self.visa_number = visa_number

    def get_foreign_passport_info(self):
       self.get_passport_info()
       print(f'Visa: {self.visa}')
       print(f'Visa Number: {self.visa_number}')

      
    def get_visa(self):
        return self.visa

    def get_visa_number(self):
        return self.visa_number