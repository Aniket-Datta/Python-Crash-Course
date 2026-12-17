# Count login attempts, with a way to reset the counter
class User:
    def __init__(self, username):
        self.username = username
        self.login_attempts = 0

    def increment_login_attempts(self):
        self.login_attempts += 1

    def reset_login_attempts(self):
        self.login_attempts = 0


user = User("aniket")
user.increment_login_attempts()
user.increment_login_attempts()
user.increment_login_attempts()
print("Attempts:", user.login_attempts)

user.reset_login_attempts()
print("After reset:", user.login_attempts)
