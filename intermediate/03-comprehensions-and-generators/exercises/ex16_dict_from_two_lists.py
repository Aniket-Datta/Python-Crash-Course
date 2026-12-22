# zip() pairs two lists item by item; a dict comprehension turns them into a dict
names = ["Asha", "Ravi", "Meera"]
scores = [88, 72, 95]

result = {name: score for name, score in zip(names, scores)}
print(result)
