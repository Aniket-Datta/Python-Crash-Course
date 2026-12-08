from pathlib import Path

def count_words(path):
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("Missing:", path.name)
        return 0
    else:
        words = text.split()
        print(path.name, "has", len(words), "words")
        return len(words)


p = Path("story.txt")
p.write_text("Python makes file handling fun and safe\n", encoding="utf-8")
count_words(p)
count_words(Path("nope.txt"))
