# Only run the function when the user is logged in
from functools import wraps


def login_required(func):
    @wraps(func)
    def wrapper(user, *args, **kwargs):
        if not user["logged_in"]:
            print(f"{user['name']}, please log in first")
            return None
        return func(user, *args, **kwargs)
    return wrapper


@login_required
def send_message(user, text, times=1):
    for _ in range(times):
        print(f"{user['name']} says: {text}")


asha = {"name": "Asha", "logged_in": True}
ravi = {"name": "Ravi", "logged_in": False}

send_message(asha, "Hello", times=2)
send_message(ravi, "Hi")
print(send_message.__name__)   # send_message - kept by wraps
