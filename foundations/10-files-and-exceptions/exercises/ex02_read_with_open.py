from pathlib import Path

path = Path("note.txt")
path.write_text("Line 1\nLine 2\nLine 3\n", encoding="utf-8")

with open(path, "r", encoding="utf-8") as file:
    contents = file.read()

print(contents)
