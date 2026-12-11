# b = a      -> same list with two names (a reference)
# b = a[:]   -> a real copy you can change on its own
a = ["pen", "book"]

same = a      # reference
copy = a[:]   # copy

copy.append("bag")
print("a:   ", a)     # unchanged by the copy
print("copy:", copy)

same.append("ruler")
print("a:   ", a)     # changed! same and a are one list
