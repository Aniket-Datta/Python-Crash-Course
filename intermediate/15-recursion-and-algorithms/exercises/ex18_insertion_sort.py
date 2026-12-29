# Slide each item to the left until it is in the right place, like cards
def insertion_sort(items):
    items = items[:]
    for i in range(1, len(items)):
        while i > 0 and items[i - 1] > items[i]:
            items[i - 1], items[i] = items[i], items[i - 1]
            i -= 1
    return items


print(insertion_sort([7, 3, 5, 1]))                 # [1, 3, 5, 7]
print(insertion_sort(["kiwi", "apple", "mango"]))   # works for words too
