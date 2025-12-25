class Employer:
    def __init__(self, name, age, experience):
        self.name = name
        self.age = age
        self.experience = experience


    def get_class_info(self):
        print("This is Employer class")

    def __str__(self):
        return (f"Name of Employer: {self.name}\n"
                f"Age: {self.age}\n" 
                f"Experience: {self.experience}")

    def __int__(self):
        return self.age


class President(Employer):
    def __init__(self, name, age, experience, company):
        super().__init__(name, age, experience)
        self.company = company

    def get_class_info(self):
        print("This is President class")

    def __str__(self):
        return (f"Name of President: {self.name}\n"
                f"Age: {self.age}\n"
                f"Experience: {self.experience}\n"
                f"Company: {self.company}")

    def __int__(self):
        return self.age

class Manager(Employer):
    def __init__(self, name, age, experience, department):
        super().__init__(name, age, experience)
        self.department = department

    def get_class_info(self):
        print("This is Manager class")

    def __str__(self):
        return (f"Name of Manager: {self.name}\n"
                f"Age: {self.age}\n"
                f"Experience: {self.experience}\n"
                f"Department: {self.department}")

    def __int__(self):
        return self.age

class Worker(Employer):
    def __init__(self, name, age, experience, workshop):
        super().__init__(name, age, experience)
        self.workshop = workshop

    def get_class_info(self):
        print("This is Worker class")

    def __str__(self):
        return (f"Name of Worker: {self.name}\n"
                f"Age: {self.age}\n"
                f"Experience: {self.experience}\n"
                f"Workshop: {self.workshop}")

    def __int__(self):
        return self.age


jo = President("John", 23, 3, "Kola")
print(jo)
print(jo.__int__())