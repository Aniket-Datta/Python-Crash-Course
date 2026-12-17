# Turn each mark into a letter grade using an elif chain
marks = [92, 74, 66, 51, 38]

for mark in marks:
    if mark >= 90:
        grade = "A"
    elif mark >= 70:
        grade = "B"
    elif mark >= 60:
        grade = "C"
    elif mark >= 40:
        grade = "D"
    else:
        grade = "F"
    print(f"{mark} -> {grade}")
