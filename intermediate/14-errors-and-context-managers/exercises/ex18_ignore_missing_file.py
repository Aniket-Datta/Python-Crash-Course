# suppress skips one type of error, so a missing file is not a problem
from contextlib import suppress
from pathlib import Path

path = Path("practice_old_notes.txt")
path.write_text("old notes", encoding="utf-8")

for attempt in [1, 2]:
    with suppress(FileNotFoundError):
        path.unlink()                         # the second time, the file is gone
        print(f"Attempt {attempt}: deleted")
    print(f"Attempt {attempt}: no crash")
