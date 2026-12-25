# Add up the spending for each category
import csv
import io

data = io.StringIO(
    "category,amount\n"
    "Food,120\n"
    "Travel,60\n"
    "Food,80\n"
    "Books,250\n"
    "Travel,40\n"
)

totals = {}
for row in csv.DictReader(data):
    category = row["category"]
    # get() gives 0 the first time a category appears
    totals[category] = totals.get(category, 0) + int(row["amount"])

for category, total in totals.items():
    print(f"{category}: {total}")   # Food 200, Travel 100, Books 250
