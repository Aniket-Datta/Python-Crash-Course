from pathlib import Path

path = Path("pi_digits.txt")
path.write_text("3.1415926535\n  8979323846\n", encoding="utf-8")

text = path.read_text(encoding="utf-8")
print("raw:")
print(text)

print("stripped:")
print(text.strip())
