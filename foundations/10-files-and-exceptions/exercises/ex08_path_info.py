from pathlib import Path

path = Path("data.txt")
path.write_text("some content\n", encoding="utf-8")

print("exists:", path.exists())
print("name:", path.name)
print("suffix:", path.suffix)
print("stem:", path.stem)
