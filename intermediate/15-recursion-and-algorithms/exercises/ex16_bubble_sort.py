# Swap neighbours in the wrong order; the biggest item moves to the end
def bubble_sort(items):
    items = items[:]   # work on a copy
    for end in range(len(items) - 1, 0, -1):
        for i in range(end):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
        print("After a round:", items)
    return items


numbers = [5, 2, 9, 1]
print("Sorted:", bubble_sort(numbers))   # [1, 2, 5, 9]
print("Original:", numbers)              # not changed
