# sum/len gives the average; round(value, 1) keeps 1 decimal
scores = [78, 95, 61, 88, 72]

average = sum(scores) / len(scores)

print("Scores:", scores)
print("Average:", round(average, 1))
print("Highest:", max(scores))
print("Lowest:", min(scores))
