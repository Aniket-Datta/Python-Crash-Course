# Wrapping by hand: pass a function in, get a new one back
def announce(func):
    def wrapper():
        print("Starting")
        func()
        print("Done")
    return wrapper


def work():
    print("Working")


work = announce(work)   # the @ sign is a short way to write this line
work()
