# A flag (active) controls when the loop stops
# Simulated inputs instead of input():
messages = ["hi", "how are you?", "quit"]
index = 0
active = True

while active:
    message = messages[index]
    index += 1
    print("You said:", message)

    if message == "quit":
        active = False

print("Program ended.")
