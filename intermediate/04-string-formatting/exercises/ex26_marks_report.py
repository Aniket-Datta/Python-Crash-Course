# Split "name,marks" lines and print an aligned report
lines = ["Asha,45", "Ravi,38", "Meera,50"]
full_marks = 50

print(f"{'Name':<8}{'Marks':>6}{'Percent':>9}")
print("-" * 23)

for line in lines:
    name, marks = line.split(",")
    marks = int(marks)              # split gives text, so convert it
    print(f"{name:<8}{marks:>6}{marks / full_marks:>9.0%}")
