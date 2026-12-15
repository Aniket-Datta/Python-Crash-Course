# The parrot repeats everything until you say 'quit'
# Try this interactively:
# message = input("Tell me something: ")

# Runnable example: simulated inputs
messages = ["hello", "python is fun", "quit"]
index = 0
message = ""

while message != "quit":
    message = messages[index]
    index += 1
    if message != "quit":
        print("Parrot:", message)

print("Parrot flew away.")
