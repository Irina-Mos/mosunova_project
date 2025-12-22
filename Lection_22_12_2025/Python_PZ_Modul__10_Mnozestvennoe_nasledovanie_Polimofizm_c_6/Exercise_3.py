class Pets:
    def __init__(self):
        self.sound = ""
        self.show = ""
        self.type = ""

    def get_pet(self):
        print(f'Sound: {self.sound}')
        print(f'Name: {self.show}')
        print(f'Type: {self.type}')

class Dog(Pets):
    def __init__(self, sound, show, type):
        super().__init__()
        self.sound = sound
        self.show = show
        self.type = type


    def get_sound_dog(self):
        print(f'Sound: {self.sound}')

    def get_show_dog(self):
        print(f'Name: {self.show}')

    def get_type_dog(self):
        print(f'Type: {self.type}')




class Cat(Pets):
    def __init__(self, sound, show, type):
        super().__init__()
        self.sound = sound
        self.show = show
        self.type = type

    def get_sound_cat(self):
        print(f'Sound: {self.sound}')

    def get_show_cat(self):
        print(f'Name: {self.show}')

    def get_type_cat(self):
        print(f'Type: {self.type}')


class Parrot(Pets):
    def __init__(self, sound, show, type):
        super().__init__()
        self.sound = sound
        self.show = show
        self.type = type

    def get_sound_parrot(self):
        print(f'Sound: {self.sound}')

    def get_show_parrot(self):
        print(f'Name: {self.show}')

    def get_type_parrot(self):
        print(f'Type: {self.type}')


class Hamster(Pets):
    def __init__(self, sound, show, type):
        super().__init__()
        self.sound = sound
        self.show = show
        self.type = type

    def get_sound_hamster(self):
        print(f'Sound: {self.sound}')

    def get_show_hamster(self):
        print(f'Name: {self.show}')

    def get_type_hamster(self):
        print(f'Type: {self.type}')


def Hola():
    hola = Hamster("Kar", "Holandia", "Dzungarian")
    hola.get_sound_hamster()
    hola.get_show_hamster()
    hola.get_type_hamster()
    hola.get_pet()

Hola()