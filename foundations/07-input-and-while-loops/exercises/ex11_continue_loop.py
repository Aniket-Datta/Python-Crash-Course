# continue skips the rest of this round and jumps to the next one
number = 0

while number < 10:
    number += 1
    if number % 2 == 1:
        continue  # odd: skip the print
    print(number)
