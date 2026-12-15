# Move each user from one list to another with while + pop()
unconfirmed_users = ["asha", "ravi", "meera"]
confirmed_users = []

while unconfirmed_users:
    user = unconfirmed_users.pop()
    print(f"Verifying user: {user.title()}")
    confirmed_users.append(user)

print("Confirmed users:")
for user in confirmed_users:
    print(user.title())
