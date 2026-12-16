# Keep adding to a total and print it after each day
daily_steps = [5200, 8100, 6400, 9000, 7500]
total = 0

for day, steps in enumerate(daily_steps, start=1):  # enumerate numbers each item
    total += steps
    print(f"Day {day}: +{steps} steps, total so far {total}")
