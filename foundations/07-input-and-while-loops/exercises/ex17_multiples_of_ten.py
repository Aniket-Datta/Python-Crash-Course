# Check if a number is a multiple of 10 using %
# Try this interactively:
# number = int(input("Enter a number: "))

# Runnable example:
number_text = "70"
number = int(number_text)
print("Enter a number:", number_text)

if number % 10 == 0:
    print(f"{number} is a multiple of 10.")
else:
    print(f"{number} is not a multiple of 10.")
