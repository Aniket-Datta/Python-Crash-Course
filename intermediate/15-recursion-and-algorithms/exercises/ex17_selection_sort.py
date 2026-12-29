# Find the smallest item that is left and swap it into the next place
def selection_sort(items):
    items = items[:]
    for start in range(len(items)):
        smallest = start
        for i in range(start + 1, len(items)):
            if items[i] < items[smallest]:
                smallest = i   # remember where the smallest one is
        items[start], items[smallest] = items[smallest], items[start]
    return items


print(selection_sort([64, 25, 12, 22, 11]))   # [11, 12, 22, 25, 64]
