# Keep asking until the input is a valid number
# Try this interactively:
# age_text = input("Enter your age: ")

# Runnable example: simulated tries (two bad, one good)
tries = ["abc", "", "21"]
index = 0

while True:
    age_text = tries[index]
    index += 1
    print("Enter your age:", age_text)

    if age_text.isdigit():  # True only if every character is 0-9
        age = int(age_text)
        break
    print("That's not a number, try again.")

print(f"Thanks! You are {age}.")
