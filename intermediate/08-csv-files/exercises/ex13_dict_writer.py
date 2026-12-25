# DictWriter needs the column names in fieldnames
import csv
import io

books = [
    {"title": "Dune", "pages": 412},
    {"title": "Emma", "pages": 474},
]

output = io.StringIO()
writer = csv.DictWriter(output, fieldnames=["title", "pages"])
writer.writeheader()
writer.writerows(books)

print(output.getvalue())
