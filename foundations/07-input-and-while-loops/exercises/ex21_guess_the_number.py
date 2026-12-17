# Guess a secret number with high/low hints
# Try this interactively:
# guess = int(input("Your guess: "))

# Runnable example: simulated guesses
secret = 42
guesses = [50, 25, 40, 42]
index = 0
attempts = 0

while True:
    guess = guesses[index]
    index += 1
    attempts += 1
    print("Your guess:", guess)

    if guess > secret:
        print("Too high!")
    elif guess < secret:
        print("Too low!")
    else:
        print(f"Correct! You took {attempts} attempts.")
        break
