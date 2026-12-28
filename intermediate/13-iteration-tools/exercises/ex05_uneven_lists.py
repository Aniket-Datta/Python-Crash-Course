# zip stops at the shortest list, zip_longest carries on to the end
from itertools import zip_longest

guests = ["Asha", "Ravi", "Meera"]
seats = ["A1", "A2"]

print("zip:")
for guest, seat in zip(guests, seats):
    print(guest, seat)          # Meera is missing

print("zip_longest:")
for guest, seat in zip_longest(guests, seats, fillvalue="no seat"):
    print(guest, seat)          # Meera no seat
