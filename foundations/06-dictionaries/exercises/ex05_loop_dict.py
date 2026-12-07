capitals = {
    "India": "New Delhi",
    "Japan": "Tokyo",
    "France": "Paris",
}

print("Keys:")
for country in capitals:
    print("-", country)

print("Pairs:")
for country, capital in capitals.items():
    print(country, "->", capital)

print("Values:")
for capital in capitals.values():
    print("-", capital)
