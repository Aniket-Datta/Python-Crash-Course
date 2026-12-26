# maxlen=3 drops the oldest page when a new one arrives
from collections import deque

recent = deque(maxlen=3)

for page in ["home", "news", "shop", "cart", "help"]:
    recent.append(page)
    print(f"Visited {page}: {list(recent)}")
