# 📁 Module 16 — Files and Folders

*Create, find, copy and tidy up files with Python.*

Works on **Windows**, **macOS**, and **Linux**. You only need Python 3.10+.

| Time | Level | You'll learn | You'll use |
|:---:|:---:|:---|:---|
| ~35 min | Intermediate | Working with whole folders | `pathlib`, `glob`, `shutil`, `tempfile` |

---

## 1. Practise in a temporary folder

`TemporaryDirectory` makes a folder that is deleted when the `with` block ends,
so your practice files never touch your real ones:

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as name:
    folder = Path(name)
    path = folder / "notes.txt"
    path.write_text("Hello", encoding="utf-8")
    print(path.exists())   # True

print(path.exists())       # False - the folder is gone
```

## 2. The parts of a path

```python
from pathlib import Path

path = Path("school") / "maths" / "notes.txt"
print(path.name)          # notes.txt
print(path.stem)          # notes
print(path.suffix)        # .txt
print(path.parent.name)   # maths
print(path.with_suffix(".md").name)   # notes.md
```

None of this needs the file to exist.

## 3. Make folders

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as name:
    photos = Path(name) / "photos" / "2024"
    photos.mkdir(parents=True, exist_ok=True)
    print(photos.is_dir())   # True
```

- `parents=True` also makes the folders in between.
- `exist_ok=True` means no error if the folder is already there.

## 4. Look inside folders

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as name:
    folder = Path(name)
    (folder / "old").mkdir()
    for file_name in ["a.txt", "b.csv", "old/c.txt"]:
        (folder / file_name).write_text("Hello", encoding="utf-8")

    for path in sorted(folder.iterdir()):       # everything in this folder
        print(path.name, path.is_file())

    print([p.name for p in sorted(folder.glob("*.txt"))])    # ['a.txt']
    print([p.name for p in sorted(folder.rglob("*.txt"))])   # ['a.txt', 'c.txt']
    print((folder / "a.txt").stat().st_size, "bytes")        # 5 bytes
```

`glob` looks in one folder, `rglob` looks in the folders inside it too. The order
is not fixed, so use `sorted`.

## 5. Rename, copy, move and delete

```python
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as name:
    folder = Path(name)
    old = folder / "draft.txt"
    old.write_text("Hello", encoding="utf-8")

    new = old.rename(folder / "final.txt")      # rename gives back the new path
    shutil.copy(new, folder / "backup.txt")     # now there are two files

    archive = folder / "archive"
    archive.mkdir()
    shutil.move(new, archive / "final.txt")     # move into another folder

    (folder / "backup.txt").unlink()            # delete one file
    print([p.name for p in folder.iterdir()])   # ['archive']

    shutil.rmtree(archive)                      # delete a folder and all of its files
    print(archive.exists())                     # False
```

`rmdir` only deletes an **empty** folder, which makes it safer than `rmtree`.
Deleted files do not go to the recycle bin, so check the path first.

---

## 🎯 Try these

1. Print the name, stem and suffix of a path.
2. Make 3 files in a temporary folder and list them.
3. Find every `.txt` file with `glob`.
4. Copy a file, then delete the copy.

## ✅ Quick check

- `TemporaryDirectory` cleans up after itself.
- `glob` searches one folder, `rglob` searches the folders inside too.
- `rename` and `shutil.move` move a file; `shutil.copy` keeps the first one.
- `unlink` deletes a file, `rmdir` an empty folder, `rmtree` everything.
