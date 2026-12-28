# combinations(teams, 2) makes every pair once: A-B, but not B-A again
from itertools import combinations

teams = ["Tigers", "Lions", "Bears", "Eagles"]
matches = list(combinations(teams, 2))

for number, (home, away) in enumerate(matches, start=1):
    print(f"Match {number}: {home} vs {away}")   # 6 matches
