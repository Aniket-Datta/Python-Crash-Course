# First in, first out: join at the end, get served from the front
from collections import deque

queue = deque()
for name in ["Asha", "Ravi", "Meera"]:
    queue.append(name)
    print(f"{name} joined the queue")

while queue:                    # stops when the queue is empty
    person = queue.popleft()
    print(f"Serving {person}, {len(queue)} waiting")
