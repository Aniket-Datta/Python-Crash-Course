# Each person has a list of favorite numbers
favorite_numbers = {
    "asha": [7, 11, 42],
    "ravi": [3],
    "meera": [8, 16, 24, 32],
}

for name, numbers in favorite_numbers.items():
    print(f"{name.title()}'s favorite numbers: {numbers}")
