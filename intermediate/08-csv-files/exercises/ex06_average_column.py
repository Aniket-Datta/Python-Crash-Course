# float() handles prices with a decimal point
import csv
import io

data = io.StringIO("item,price\nPen,10.50\nBook,45.25\nRuler,15.00\n")
reader = csv.reader(data)
next(reader)

prices = [float(row[1]) for row in reader]
average = sum(prices) / len(prices)
print(f"Average price: {average:.2f}")   # 23.58
