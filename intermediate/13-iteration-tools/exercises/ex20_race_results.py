# Pair runners with times, sort by time and print numbered places
runners = ["Asha", "Ravi", "Meera", "Amit"]
times = [12.4, 11.9, 12.1, 13.0]

results = sorted(zip(runners, times), key=lambda result: result[1])
best_time = results[0][1]

for place, (name, time) in enumerate(results, start=1):
    print(f"{place}. {name:<6} {time:.1f}s  (+{time - best_time:.1f})")

print("All under 15 seconds?", all(time < 15 for time in times))   # True
