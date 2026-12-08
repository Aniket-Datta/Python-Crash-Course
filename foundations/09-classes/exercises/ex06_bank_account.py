class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited", amount, "-> balance:", self.balance)

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds. Balance:", self.balance)
            return
        self.balance -= amount
        print("Withdrew", amount, "-> balance:", self.balance)


account = BankAccount("Asha", 100)
account.deposit(50)
account.withdraw(30)
account.withdraw(500)
print("Final balance:", account.balance)
