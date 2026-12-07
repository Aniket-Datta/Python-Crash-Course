# Simulated input loop (same logic as an interactive prompt).
commands = ["hello", "status", "unknown", "quit"]
index = 0
message = ""

while message != "quit":
    message = commands[index]
    index += 1
    print("Command:", message)

    if message == "hello":
        print("Hi there!")
    elif message == "status":
        print("All systems go.")
    elif message == "quit":
        print("Goodbye!")
    else:
        print("Unknown command.")
