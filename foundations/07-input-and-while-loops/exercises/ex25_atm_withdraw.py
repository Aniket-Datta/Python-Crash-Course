# Withdraw money, refusing any amount bigger than the balance
# Simulated inputs instead of input():
requests = ["500", "2000", "300", "quit"]
index = 0
balance = 1000

while True:
    entry = requests[index]
    index += 1
    if entry == "quit":
        break

    amount = int(entry)
    if amount > balance:
        print(f"Cannot withdraw Rs {amount}: balance is only Rs {balance}.")
    else:
        balance -= amount
        print(f"Withdrew Rs {amount}. Balance: Rs {balance}.")

print("Final balance:", balance)
