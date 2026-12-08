from pathlib import Path

path = Path("log.txt")
path.write_text("start\n", encoding="utf-8")

with open(path, "a", encoding="utf-8") as file:
    file.write("middle\n")
    file.write("end\n")

print(path.read_text(encoding="utf-8"))
