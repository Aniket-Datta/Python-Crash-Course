# Same as ex25, but when a file is missing just skip it silently with pass
from pathlib import Path

Path("cats.txt").write_text("Whiskers\nTom\n", encoding="utf-8")

for filename in ["cats.txt", "dogs.txt"]:
    try:
        text = Path(filename).read_text(encoding="utf-8")
        print(f"{filename}: {text.strip()}")
    except FileNotFoundError:
        pass  # missing file: say nothing, just move on

print("Done (missing files were skipped).")
