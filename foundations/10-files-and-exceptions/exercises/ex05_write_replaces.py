from pathlib import Path

path = Path("output.txt")
path.write_text("first version\n", encoding="utf-8")
print("Before:", path.read_text(encoding="utf-8").strip())

path.write_text("second version\n", encoding="utf-8")
print("After:", path.read_text(encoding="utf-8").strip())
