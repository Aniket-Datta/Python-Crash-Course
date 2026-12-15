# Fill a dictionary from a polling loop
# Try this interactively:
# name = input("What is your name? ")
# place = input("Where would you like to travel? ")
# repeat = input("Anyone else? (yes/no) ")

# Runnable example: simulated answers
answers = [("Asha", "Japan", "yes"), ("Ravi", "Iceland", "no")]
index = 0
responses = {}
polling_active = True

while polling_active:
    name, place, repeat = answers[index]
    index += 1
    responses[name] = place

    if repeat == "no":
        polling_active = False

print("--- Poll results ---")
for name, place in responses.items():
    print(f"{name} would like to visit {place}.")
