# total is kept between calls, without a global variable
def make_wallet(budget):
    total = 0

    def spend(amount):
        nonlocal total
        total += amount
        return f"Spent {total}, left {budget - total}"
    return spend


spend = make_wallet(500)
print(spend(120))   # Spent 120, left 380
print(spend(80))    # Spent 200, left 300
