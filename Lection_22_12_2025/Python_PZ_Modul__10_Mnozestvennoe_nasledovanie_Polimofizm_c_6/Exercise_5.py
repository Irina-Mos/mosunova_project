class Employer:
    def __init__(self, name, age, experience):
        self.name = name
        self.age = age
        self.experience = experience


    def get_class_info(self):
        print("This is Employer class")




class President(Employer):
    def __init__(self):
        pass

    def get_class_info(self):
        print("This is President class")

class Manager(Employer):
    def __init__(self):
        pass

    def get_class_info(self):
        print("This is Manager class")

class Worker(Employer):
    def __init__(self):
        pass

    def get_class_info(self):
        print("This is Worker class")