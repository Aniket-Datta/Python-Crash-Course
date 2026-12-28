# An error can carry extra data for the code that catches it
class LowBalanceError(Exception):
    def __init__(self, missing):
        super().__init__(f"You need Rs {missing} more")   # the message
        self.missing = missing                            # the extra data


def pay(balance, price):
    if price > balance:
        raise LowBalanceError(price - balance)
    return balance - price


print("Left:", pay(500, 120))   # Left: 380

try:
    pay(100, 250)
except LowBalanceError as error:
    print(error)                               # You need Rs 150 more
    print("Amount to add:", error.missing)     # 150
