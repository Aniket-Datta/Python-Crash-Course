# Count how often "the" appears, ignoring case
from pathlib import Path

path = Path("article.txt")
path.write_text("The cat sat. THE dog ran. the end.\n", encoding="utf-8")

text = path.read_text(encoding="utf-8")
count = text.lower().count("the")  # .count() counts overlapping-free matches

print(f"'the' appears {count} times.")
