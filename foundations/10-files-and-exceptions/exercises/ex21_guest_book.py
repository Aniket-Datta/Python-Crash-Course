# Append guests one per line, then read the whole file back
from pathlib import Path

path = Path("guest_book.txt")
path.write_text("", encoding="utf-8")  # start with an empty file

# Simulated guests (instead of input() in a loop)
for name in ["Asha", "Ravi", "Meera"]:
    with open(path, "a", encoding="utf-8") as file:  # "a" means append
        file.write(name + "\n")

print("--- Guest book ---")
print(path.read_text(encoding="utf-8"))
