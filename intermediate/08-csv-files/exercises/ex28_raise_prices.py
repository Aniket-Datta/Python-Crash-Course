# Change a value in each row, then write the rows out again
import csv
import io

data = io.StringIO("item,price\nPen,10.00\nBook,45.50\n")
output = io.StringIO()

reader = csv.DictReader(data)
writer = csv.DictWriter(output, fieldnames=["item", "price"])
writer.writeheader()

for row in reader:
    new_price = float(row["price"]) * 1.1   # 10% more
    row["price"] = f"{new_price:.2f}"
    writer.writerow(row)

print(output.getvalue())   # Pen 11.00, Book 50.05
