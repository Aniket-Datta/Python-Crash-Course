# A dictionary of dictionaries: each city has its own details
cities = {
    "tokyo": {"country": "Japan", "population": "37M", "fact": "busiest metro"},
    "cairo": {"country": "Egypt", "population": "20M", "fact": "near the pyramids"},
    "oslo": {"country": "Norway", "population": "1M", "fact": "very green city"},
}

for city, info in cities.items():
    print(f"{city.title()}")
    print(f"  Country: {info['country']}")
    print(f"  Population: {info['population']}")
    print(f"  Fact: {info['fact']}")
