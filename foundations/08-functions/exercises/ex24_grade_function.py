# One function decides the grade; reuse it for every mark
def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 40:
        return "C"
    else:
        return "F"


for marks in [95, 72, 55, 30]:
    print(f"{marks} -> {get_grade(marks)}")
