class Animal:
    def __init__(self):
        self.name = ""
        self.weight = int
        self.height = int
        self.sound = ""

    def enter_animal(self, name, weight, height, sound):
        self.name = name
        self.weight = weight
        self.height = height
        self.sound = sound

    def enter_name(self, name):
        self.name = name

    def enter_weight(self, weight):
        self.weight = weight

    def enter_height(self, height):
        self.height = height

    def enter_sound(self, sound):
        self.sound = sound

    def get_animal_info(self):
        print(f'Name: {self.name}')
        print(f'Weight: {self.weight}')
        print(f'Height: {self.height}')
        print(f'Sound: {self.sound}')

    def get_name(self):
        return self.name

    def get_weight(self):
        return self.weight

    def get_height(self):
        return self.height

    def get_sound(self):
        return self.sound

class Tiger(Animal):
    def __init__(self):
        super().__init__()
        self.color = ""

    def enter_tiger(self, name, weight, height, sound, color):
        self.enter_animal(name, weight, height, sound)
        self.color = color

    def enter_color(self, color):
        self.color = color

    def get_tiger_info(self):
        self.get_animal_info()
        print(f'Color: {self.color}')

    def get_color(self):
        return self.color

class Crocodile(Animal):
    def __init__(self):
        super().__init__()
        self.swim_speed = int
        self.bite_force = int

    def enter_crocodile(self, name, weight, height, sound, swim_speed, bite_force):
        self.enter_animal(name, weight, height, sound)
        self.swim_speed = swim_speed
        self.bite_force = bite_force

    def enter_swim_speed(self, swim_speed):
        self.swim_speed = swim_speed

    def enter_bite_force(self, bite_force):
        self.bite_force = bite_force

    def get_crocodile_info(self):
        self.get_animal_info()
        print(f'Swim speed: {self.swim_speed}')
        print(f'Bite force: {self.bite_force}')

    def get_swim_speed(self):
        return self.swim_speed

    def get_bite_force(self):
        return self.bite_force

class Kangaroo(Animal):
    def __init__(self):
        super().__init__()
        self.jump = int

    def enter_kangaroo(self, name, weight, height, sound, jump):
        self.enter_animal(name, weight, height, sound)
        self.jump = jump

    def enter_jump(self, jump):
        self.jump = jump

    def get_kangaroo_info(self):
        self.get_animal_info()
        print(f'Jump: {self.jump}')

    def get_jump(self):
        return self.jump


def kroc():
    croco = Crocodile()
    croco.enter_crocodile("Lisenok", 60, 30, "Clac", 15, 30)
    croco.get_crocodile_info()

kroc()