class BankAccount:
    def __init__(self, balance: float, owner: str):
        self.__balance = balance
        self.__owner = owner

    def set_deposit(self, deposit: float):
        if deposit >= 0:
            self.__balance += deposit
        else:
            print("The amount must be positive.")

    def set_withdraw(self, withdraw: float):
        if withdraw <= self.__balance:
            self.__balance -= withdraw
        else:
            print("You can't withdraw more than you have on your balance.")

    def get_balance(self):
        return self.__balance

    def get_owner(self):
        return self.__owner


lk = BankAccount(100, "Lin Kool")
print(lk.get_balance())
lk.set_deposit(10)
print(lk.get_balance())
lk.set_withdraw(100)
print(lk.get_balance())