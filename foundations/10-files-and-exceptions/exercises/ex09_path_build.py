from pathlib import Path

folder = Path("data")
file_path = folder / "info.txt"
print("path:", file_path)

folder.mkdir(exist_ok=True)
file_path.write_text("stored in a folder\n", encoding="utf-8")
print(file_path.read_text(encoding="utf-8").strip())
