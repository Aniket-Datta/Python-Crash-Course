# Keep the top 3 high scores in a JSON file
import json
from pathlib import Path

path = Path("high_scores.json")

# Load existing scores, or start with an empty list if the file is missing
try:
    scores = json.loads(path.read_text(encoding="utf-8"))
except FileNotFoundError:
    scores = []

new_score = 850
scores.append(new_score)
scores.sort(reverse=True)
scores = scores[:3]  # keep only the top 3

path.write_text(json.dumps(scores), encoding="utf-8")
print("Top scores:", scores)
