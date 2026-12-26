# defaultdict(list) starts every new key with an empty list
from collections import defaultdict

names = ["Asha", "Ravi", "Amit", "Meera", "Rohan"]

groups = defaultdict(list)
for name in names:
    groups[name[0]].append(name)   # name[0] is the first letter

for letter, members in groups.items():
    print(f"{letter}: {', '.join(members)}")
