class BankAccount:
    def __init__(self, name, initial_amount):
        self.name = name
        self.initial_amount = initial_amount
    def deposit(self, amount):
        self.initial_amount += amount
    def withdraw(self, amount):
        if amount<self.initial_amount:
            print("can't withdraw, not enough money")
        else:
            self.initial_amount -= amount