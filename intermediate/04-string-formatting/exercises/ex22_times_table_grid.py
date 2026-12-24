# A 5x5 times table: the width of 4 keeps every column lined up
for row in range(1, 6):
    for column in range(1, 6):
        print(f"{row * column:>4}", end="")   # end="" stays on the same line
    print()                                   # move to the next line
