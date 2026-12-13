# .items() gives you each key AND value together
capitals = {"India": "New Delhi", "Japan": "Tokyo", "France": "Paris"}

for country, capital in capitals.items():
    print(f"The capital of {country} is {capital}.")
