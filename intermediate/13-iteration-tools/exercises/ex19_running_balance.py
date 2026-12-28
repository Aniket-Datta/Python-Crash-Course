# accumulate gives the total so far after each item
from itertools import accumulate

changes = [500, -120, 300, -80]   # minus means money taken out

for change, balance in zip(changes, accumulate(changes)):
    print(f"{change:>5} -> balance {balance}")   # ends at 600
