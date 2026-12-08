from pathlib import Path

path = Path("lines.txt")
path.write_text("apple\nbanana\ncherry\n", encoding="utf-8")

with open(path, "r", encoding="utf-8") as file:
    for line in file:
        print("LINE:", line.rstrip())
