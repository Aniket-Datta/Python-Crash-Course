# Flatten a list of lists: loop the outer list, then each inner item
grid = [[1, 2, 3], [4, 5], [6, 7, 8]]
flat = [item for row in grid for item in row]
print(flat)
