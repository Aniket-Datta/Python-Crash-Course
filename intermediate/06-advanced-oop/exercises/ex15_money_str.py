# __str__ formats the object for print()
class Money:
    def __init__(self, amount):
        self.amount = amount

    def __str__(self):
        return f"Rs {self.amount:.2f}"


print(Money(50))    # Rs 50.00
print(Money(9.5))   # Rs 9.50
