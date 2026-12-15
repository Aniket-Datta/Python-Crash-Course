# WARNING: if the loop variable never changes, the loop never ends.
# while x <= 5:
#     print(x)        <- forgot x += 1, runs forever (stop with Ctrl+C)

# A guard counter makes sure the loop stops anyway
x = 1
max_rounds = 10
rounds = 0

while x <= 5 and rounds < max_rounds:
    print(x)
    x += 1
    rounds += 1

print("Loop finished safely after", rounds, "rounds.")
