# You can call your own function on each item in a comprehension
def square(n):
    return n * n


results = [square(n) for n in range(1, 6)]
print(results)
