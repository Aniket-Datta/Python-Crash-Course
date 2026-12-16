# Cross off bought items, add one, sort, then count what's left
shopping = ["milk", "bread", "eggs", "rice", "apples"]
print("List:", shopping)

shopping.remove("bread")
shopping.remove("eggs")
print("After buying bread and eggs:", shopping)

shopping.append("butter")
shopping.sort()
print("Sorted list:", shopping)
print("Items left:", len(shopping))
