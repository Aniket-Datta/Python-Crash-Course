# enumerate gives a number and an item each time; start=1 begins at 1
shopping = ["milk", "bread", "eggs"]

for number, item in enumerate(shopping, start=1):
    print(f"{number}. {item}")
