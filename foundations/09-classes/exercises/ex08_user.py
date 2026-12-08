class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email
        self.active = True
        self.login_attempts = 0

    def describe(self):
        status = "active" if self.active else "inactive"
        print(f"User: {self.username} <{self.email}> ({status})")

    def increment_login_attempts(self):
        self.login_attempts += 1

    def reset_login_attempts(self):
        self.login_attempts = 0


user = User("asha", "asha@example.com")
user.describe()
user.increment_login_attempts()
user.increment_login_attempts()
print("Login attempts:", user.login_attempts)
user.reset_login_attempts()
print("Login attempts after reset:", user.login_attempts)
