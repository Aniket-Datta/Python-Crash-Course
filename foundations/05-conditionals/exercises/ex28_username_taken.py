# Compare in lowercase so "Asha" and "asha" count as the same name
current_users = ["asha", "ravi", "meera"]
new_users = ["Asha", "Dev", "RAVI", "kabir"]

current_lower = [name.lower() for name in current_users]

for new_user in new_users:
    if new_user.lower() in current_lower:
        print(f"{new_user}: name taken, pick another.")
    else:
        print(f"{new_user}: available!")
