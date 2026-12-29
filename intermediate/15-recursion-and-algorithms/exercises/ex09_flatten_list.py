# When an item is a list, flatten that list too
def flatten(items):
    flat = []
    for item in items:
        if isinstance(item, list):       # is this item a list?
            flat.extend(flatten(item))   # extend adds all of its items
        else:
            flat.append(item)
    return flat


print(flatten([1, [2, 3], [4, [5, [6]]]]))   # [1, 2, 3, 4, 5, 6]
