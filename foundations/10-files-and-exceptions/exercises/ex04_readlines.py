from pathlib import Path

path = Path("names.txt")
path.write_text("Asha\nBen\nChloe\n", encoding="utf-8")

with open(path, "r", encoding="utf-8") as file:
    lines = file.readlines()

print(lines)
clean = [line.rstrip() for line in lines]
print(clean)
