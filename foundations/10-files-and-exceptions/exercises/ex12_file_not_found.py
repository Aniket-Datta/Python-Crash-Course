from pathlib import Path

path = Path("does_not_exist.txt")
try:
    contents = path.read_text(encoding="utf-8")
    print(contents)
except FileNotFoundError:
    print("File not found:", path.name)
