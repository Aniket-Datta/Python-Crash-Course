from pathlib import Path

path = Path("multi.txt")
with open(path, "w", encoding="utf-8") as file:
    file.write("Line A\n")
    file.write("Line B\n")
    file.write("Line C\n")

print(path.read_text(encoding="utf-8"))
