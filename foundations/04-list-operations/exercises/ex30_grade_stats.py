# Combine sum, len, sort, slice and a comprehension for a full report
marks = [55, 38, 72, 90, 41, 29, 66, 83]

average = sum(marks) / len(marks)
top_three = sorted(marks, reverse=True)[:3]
passed = [m for m in marks if m >= 40]  # keep only passing marks

print("Students:", len(marks))
print("Average:", round(average, 1))
print("Top 3:", top_three)
print("Passed (>= 40):", len(passed))
