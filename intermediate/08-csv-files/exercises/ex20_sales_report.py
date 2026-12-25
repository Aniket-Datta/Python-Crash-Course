# Read sales, work out each row's total, and print an aligned report
import csv
import io

data = io.StringIO("item,price,quantity\nPen,10.00,12\nNotebook,45.50,4\nBag,900.00,1\n")

print(f"{'Item':<10}{'Qty':>5}{'Total':>10}")
print("-" * 25)

grand_total = 0
for row in csv.DictReader(data):
    quantity = int(row["quantity"])
    total = float(row["price"]) * quantity
    grand_total += total
    print(f"{row['item']:<10}{quantity:>5}{total:>10.2f}")

print("-" * 25)
print(f"{'All sales':<15}{grand_total:>10.2f}")   # 1202.00
