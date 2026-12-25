# writerow writes one list; writerows writes many
import csv
import io

output = io.StringIO()
writer = csv.writer(output)
writer.writerow(["item", "price"])
writer.writerows([["Pen", 10], ["Book", 45]])

print(output.getvalue())   # everything written so far
