from pathlib import Path

path = Path("hello.txt")
path.write_text("Hello, file!\n", encoding="utf-8")
print(path.read_text(encoding="utf-8"))
