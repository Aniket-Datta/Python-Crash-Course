# An empty set must use set(), because {} makes an empty dict
items = set()
items.add("pen")
items.add("book")
items.add("bag")

print(sorted(items))
