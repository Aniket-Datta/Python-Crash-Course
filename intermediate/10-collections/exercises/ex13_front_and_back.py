# A deque can add and remove at the front and at the back
from collections import deque

line = deque(["B", "C"])
print("Start:       ", list(line))

line.appendleft("A")
print("Add front:   ", list(line))

line.append("D")
print("Add back:    ", list(line))

line.popleft()
print("Remove front:", list(line))

line.pop()
print("Remove back: ", list(line))   # back to B and C
