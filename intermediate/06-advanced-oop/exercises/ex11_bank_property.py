# A property can return a nicely formatted string
class Account:
    def __init__(self, balance):
        self.balance = balance

    @property
    def balance_display(self):
        return f"Rs {self.balance:,.2f}"


a = Account(12500)
print(a.balance_display)   # Rs 12,500.00
