# Leap year: divisible by 4, but not by 100 unless also by 400
years = [2000, 1900, 2024, 2023]

for year in years:
    is_leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
    if is_leap:
        print(f"{year} is a leap year.")
    else:
        print(f"{year} is not a leap year.")
