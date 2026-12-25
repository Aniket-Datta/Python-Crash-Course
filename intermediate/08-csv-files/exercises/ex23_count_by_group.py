# Count rows for each author with a dictionary
import csv
import io

data = io.StringIO(
    "title,author\n"
    "Emma,Austen\n"
    "Dracula,Stoker\n"
    "Persuasion,Austen\n"
)

counts = {}
for row in csv.DictReader(data):
    author = row["author"]
    counts[author] = counts.get(author, 0) + 1

print(counts)   # {'Austen': 2, 'Stoker': 1}
