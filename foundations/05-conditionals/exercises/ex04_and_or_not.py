age = 24
has_id = True
is_banned = False

if age >= 18 and has_id and not is_banned:
    print("Entry allowed.")
else:
    print("Entry denied.")

# Try changing the values above to see different results.
print("age:", age)
print("has_id:", has_id)
print("is_banned:", is_banned)
