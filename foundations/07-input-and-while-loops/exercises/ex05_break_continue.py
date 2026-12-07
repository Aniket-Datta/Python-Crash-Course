number = 0

while True:
    number += 1

    if number == 3:
        print("Skipping", number)
        continue

    if number == 6:
        print("Breaking at", number)
        break

    print("Number:", number)

print("Loop finished.")
