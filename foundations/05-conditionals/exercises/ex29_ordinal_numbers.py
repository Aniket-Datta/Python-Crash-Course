# For 1-9 the ending is 'st', 'nd', 'rd', then 'th'
for number in range(1, 10):
    if number == 1:
        ending = "st"
    elif number == 2:
        ending = "nd"
    elif number == 3:
        ending = "rd"
    else:
        ending = "th"
    print(f"{number}{ending}")
