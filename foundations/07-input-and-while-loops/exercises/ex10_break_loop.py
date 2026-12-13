# while True runs forever until break stops it
# Simulated inputs instead of input():
cities = ["Pune", "Goa", "quit", "Delhi"]
index = 0

while True:
    city = cities[index]
    index += 1

    if city == "quit":
        break

    print(f"I'd love to visit {city}!")

print("Done.")
