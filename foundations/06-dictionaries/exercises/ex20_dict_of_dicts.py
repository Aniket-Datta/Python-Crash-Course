# Each key (a username) points to another dictionary of details
users = {
    "asha_k": {"first": "asha", "last": "kapoor", "city": "pune"},
    "ravi_m": {"first": "ravi", "last": "menon", "city": "kochi"},
}

for username, info in users.items():
    full_name = f"{info['first']} {info['last']}"
    print(f"Username: {username}")
    print(f"  Name: {full_name.title()}")
    print(f"  City: {info['city'].title()}")
