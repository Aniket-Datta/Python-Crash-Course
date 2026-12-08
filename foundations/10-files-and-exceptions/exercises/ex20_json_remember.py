from pathlib import Path
import json

path = Path("user.json")

if path.exists():
    user = json.loads(path.read_text(encoding="utf-8"))
    print("Welcome back,", user["name"])
else:
    user = {"name": "Asha", "language": "Python"}
    path.write_text(json.dumps(user), encoding="utf-8")
    print("Saved user:", user["name"])

# Simulate next run by reading again
user = json.loads(path.read_text(encoding="utf-8"))
print("Stored:", user)
