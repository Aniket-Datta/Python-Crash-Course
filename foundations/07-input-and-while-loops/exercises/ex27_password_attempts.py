# Allow 3 attempts, then lock out
# Simulated inputs instead of input():
attempts_list = ["wrong1", "wrong2", "secret"]
correct_password = "secret"
index = 0
tries = 0
unlocked = False

while tries < 3:
    guess = attempts_list[index]
    index += 1
    tries += 1
    print(f"Attempt {tries}: {guess}")

    if guess == correct_password:
        unlocked = True
        break
    print("Wrong password.")

if unlocked:
    print("Access granted!")
else:
    print("Locked out after 3 attempts.")
