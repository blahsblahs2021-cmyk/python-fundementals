class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    
    def deposit(self,amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. Balance: {self.balance}")
        else:
            print('Invalid amount')

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdraw {amount}. Balance: {self.balance}")
        else:
            print("Not enough money!")

    def __str__(self):
        return f"{self.owner}, Balance: {self.balance} TND"

class SavingAccount(BankAccount):
    def add_interest(self):
        interest = self.balance * 0.05
        self.balance += interest
        print(f"Interest added: {interest}, Balance: {self.balance}")