# findall gives strings, so convert them before adding
import re

text = "Pen Rs 10, notebook Rs 45, bag Rs 900"
prices = re.findall(r"\d+", text)

total = 0
for price in prices:
    total += int(price)

print(prices)              # ['10', '45', '900']
print(f"Total: {total}")   # Total: 955
