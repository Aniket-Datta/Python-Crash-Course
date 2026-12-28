# zip makes the pairs, dict turns each pair into a key and a value
countries = ["India", "Japan", "France"]
capitals = ["New Delhi", "Tokyo", "Paris"]

lookup = dict(zip(countries, capitals))
print(lookup)
print(lookup["Japan"])   # Tokyo
