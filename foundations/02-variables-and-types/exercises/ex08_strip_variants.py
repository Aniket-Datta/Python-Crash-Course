# Remove extra spaces from the left, right, or both sides
# The [ ] brackets show where the text really starts and ends
value = "   python   "

print(f"raw:    [{value}]")
print(f"lstrip: [{value.lstrip()}]")  # left side only
print(f"rstrip: [{value.rstrip()}]")  # right side only
print(f"strip:  [{value.strip()}]")   # both sides
