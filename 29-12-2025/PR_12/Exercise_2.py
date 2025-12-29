class UserProfile:
    def __init__(self):
        self.__email = ""
        self.__age = int
        self.__username = ""

    def __str__(self):
        return (f'Username: {self.__username}\n'
                f'Age: {self.__age}\n'
                f'Email: {self.__email}')

    def set_email(self, email: str):
        count = 0
        for i in range(0, len(email)):
            if email[i] == "@" or email[i] == ".":
                count += 1
        try:
            if count == 2:
                self.__email = email
            else:
                raise Exception
        except Exception:
                print("Invalid Email.")

    def set_age(self, age: int):
        try:
            if age >= 13 and age <= 120:
                self.__age = age
            else:
                raise Exception
        except Exception:
            print("Age is greater than 120 or less than 13.")



    def set_username(self, username: str):
        count = 0
        for i in range(0, len(username)):
            if username[i].isspace():
                count += 1
        try:
            if (len(username) >= 3 or len(username) <= 20) and count == 0:
                self.__username = username
            else:
                raise Exception
        except Exception:
            print("Invalid Username.")

    def get_email(self):
        return self.__email

    def get_age(self):
        return self.__age

    def get_username(self):
        return self.__username




profile = UserProfile()
profile.set_age(120)
profile.set_username("lost_bin")
profile.set_email("fall@mail.com")
print(profile.__str__())
