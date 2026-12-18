# Count lines and words in a text file
from pathlib import Path

path = Path("notes.txt")
path.write_text("python is fun\nfiles are easy\nkeep practicing\n", encoding="utf-8")

text = path.read_text(encoding="utf-8")
lines = text.splitlines()          # one item per line
words = text.split()               # one item per word

print("Lines:", len(lines))
print("Words:", len(words))
