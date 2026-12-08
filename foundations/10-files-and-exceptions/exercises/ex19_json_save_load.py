from pathlib import Path
import json

path = Path("numbers.json")
numbers = [2, 3, 5, 7, 11]
path.write_text(json.dumps(numbers), encoding="utf-8")

loaded = json.loads(path.read_text(encoding="utf-8"))
print("loaded:", loaded)
print("sum:", sum(loaded))
