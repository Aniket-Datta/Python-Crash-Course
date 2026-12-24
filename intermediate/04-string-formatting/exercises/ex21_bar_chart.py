# Draw a text bar chart: aligned names, repeated "#" and right-aligned numbers
books_read = {"Asha": 7, "Ravi": 4, "Meera": 10}

print(f"{'Books read':^22}")
print("-" * 22)

for name, count in books_read.items():
    bar = "#" * count
    print(f"{name:<8}{bar:<10}{count:>4}")
