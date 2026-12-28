# The same function twice: with def, then as a one-line lambda
def add_tax(price):
    return price * 110 / 100


add_tax_short = lambda price: price * 110 / 100   # returns the value by itself

print(add_tax(200))         # 220.0
print(add_tax_short(200))   # 220.0
