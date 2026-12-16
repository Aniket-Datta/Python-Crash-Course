# Call the same function once for each item in a list
def format_price(item, price):
    return f"{item.title()}: Rs {price}"


menu = [("tea", 20), ("samosa", 15), ("coffee", 40)]

for item, price in menu:
    print(format_price(item, price))
