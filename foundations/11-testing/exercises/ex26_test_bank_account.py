# Test a class whose method can raise an error
class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount


def test_deposit():
    account = BankAccount()
    account.deposit(100)
    assert account.balance == 100


def test_withdraw():
    account = BankAccount(100)
    account.withdraw(40)
    assert account.balance == 60


def test_overdraw_raises():
    account = BankAccount(50)
    try:
        account.withdraw(100)
    except ValueError:
        return  # good: the error was raised
    assert False, "expected ValueError"


if __name__ == "__main__":
    test_deposit()
    test_withdraw()
    test_overdraw_raises()
    print("3 tests passed")
