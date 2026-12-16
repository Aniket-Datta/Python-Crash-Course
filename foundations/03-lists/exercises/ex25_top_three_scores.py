# Sort high to low, then slice the first 3
scores = [78, 95, 61, 88, 72, 99, 54]

scores.sort(reverse=True)
print("All scores:", scores)
print("Top 3:", scores[:3])
