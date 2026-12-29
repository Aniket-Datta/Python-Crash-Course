# A TemporaryDirectory is deleted when the with block ends
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as name:
    path = Path(name) / "notes.txt"
    path.write_text("Buy milk", encoding="utf-8")
    print("Inside: ", path.exists())   # True
    print("Text:   ", path.read_text(encoding="utf-8"))

print("Outside:", path.exists())       # False - deleted for us
