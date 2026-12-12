# not flips True/False; not in checks something is missing from a list
is_raining = False
banned_users = ["spam_bot", "troll42"]
user = "aniket"

if not is_raining:
    print("No rain, let's go outside.")

if user not in banned_users:
    print(f"{user} is allowed to post.")
