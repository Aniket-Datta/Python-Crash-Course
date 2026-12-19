# Save a dict as JSON, load it, change a value, save again
import json
from pathlib import Path

path = Path("profile.json")

profile = {"name": "Aniket", "city": "Kolkata", "level": 1}
path.write_text(json.dumps(profile), encoding="utf-8")

loaded = json.loads(path.read_text(encoding="utf-8"))
print("Loaded:", loaded)

loaded["level"] = 2  # level up
path.write_text(json.dumps(loaded), encoding="utf-8")
print("Updated:", json.loads(path.read_text(encoding="utf-8")))
