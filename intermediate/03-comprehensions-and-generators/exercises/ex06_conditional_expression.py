# "value if condition else other" chooses inside the comprehension
labels = ["even" if n % 2 == 0 else "odd" for n in range(1, 6)]
print(labels)
