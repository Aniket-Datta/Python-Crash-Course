# Read text, swap a word, and write the result to a new file
from pathlib import Path

source = Path("story.txt")
source.write_text("I really like cats. Cats are great.\n", encoding="utf-8")

text = source.read_text(encoding="utf-8")
new_text = text.replace("cats", "dogs").replace("Cats", "Dogs")

target = Path("story_dogs.txt")
target.write_text(new_text, encoding="utf-8")

print("Before:", text.strip())
print("After: ", target.read_text(encoding="utf-8").strip())
