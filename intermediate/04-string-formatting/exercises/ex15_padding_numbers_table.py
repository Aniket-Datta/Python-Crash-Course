# A price list: names left-aligned, prices right-aligned to 2 decimals
items = [("Tea", 20.0), ("Sandwich", 85.5), ("Coffee", 120.75)]

for name, price in items:
    print(f"{name:<10}{price:>8.2f}")
