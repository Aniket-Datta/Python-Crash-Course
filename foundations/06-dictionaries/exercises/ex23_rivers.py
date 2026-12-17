# Rivers and the country each flows through
rivers = {"nile": "egypt", "ganga": "india", "amazon": "brazil"}

for river, country in rivers.items():
    print(f"The {river.title()} runs through {country.title()}.")

print("Rivers:", list(rivers.keys()))
print("Countries (sorted):", sorted(rivers.values()))
