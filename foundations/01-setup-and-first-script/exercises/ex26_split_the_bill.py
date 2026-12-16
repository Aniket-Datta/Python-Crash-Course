# Add a 10% tip, then share the total equally
bill = 1200
tip = bill * 10 / 100
total = bill + tip
friends = 4
share = total / friends

print(f"Bill:  Rs {bill}")
print(f"Tip:   Rs {tip}")
print(f"Total: Rs {total}")
print(f"Each of {friends} friends pays Rs {share}")
