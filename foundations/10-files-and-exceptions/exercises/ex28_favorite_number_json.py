# JSON lets you save Python data to a file and load it back later
import json
from pathlib import Path

path = Path("favorite_number.json")

favorite = 42
path.write_text(json.dumps(favorite), encoding="utf-8")  # save

loaded = json.loads(path.read_text(encoding="utf-8"))     # load
print("Loaded favorite number:", loaded)
