# A nested comprehension builds a 3x3 grid of "row,col" labels
grid = [f"{r},{c}" for r in range(3) for c in range(3)]
print(grid)
