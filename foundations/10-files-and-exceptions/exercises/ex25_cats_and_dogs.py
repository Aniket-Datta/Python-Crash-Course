# Try to read two files; one is missing, so catch the error nicely
from pathlib import Path

# Create only the cats file (dogs file stays missing)
Path("cats.txt").write_text("Whiskers\nTom\n", encoding="utf-8")

for filename in ["cats.txt", "dogs.txt"]:
    try:
        text = Path(filename).read_text(encoding="utf-8")
        print(f"--- {filename} ---")
        print(text.strip())
    except FileNotFoundError:
        print(f"Sorry, {filename} does not exist.")
