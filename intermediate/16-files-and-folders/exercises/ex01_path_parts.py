# Path can split a path into parts; the file does not need to exist
from pathlib import Path

path = Path("school") / "maths" / "homework.txt"

print("Name:  ", path.name)          # homework.txt
print("Stem:  ", path.stem)          # homework
print("Suffix:", path.suffix)        # .txt
print("Folder:", path.parent.name)   # maths
