# A decorator can save a function and return it unchanged
commands = {}


def command(func):
    commands[func.__name__] = func
    return func


@command
def start():
    print("Starting the game")


@command
def stop():
    print("Stopping the game")


print(list(commands))   # ['start', 'stop']
for name in ["start", "stop", "jump"]:
    if name in commands:
        commands[name]()
    else:
        print(f"Unknown command: {name}")
