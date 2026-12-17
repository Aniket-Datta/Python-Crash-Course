# Fill a dict from a short poll
# Simulated answers instead of input():
answers = [("Asha", "Japan"), ("Ravi", "Iceland"), ("Meera", "Peru")]
index = 0
responses = {}

while len(responses) < 3:
    name, place = answers[index]
    index += 1
    responses[name] = place

print("--- Poll results ---")
for name, place in responses.items():
    print(f"{name} wants to visit {place}.")
