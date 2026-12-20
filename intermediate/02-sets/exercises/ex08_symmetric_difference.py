# Symmetric difference (^) keeps items in exactly one set, not both
monday = {"gym", "work", "lunch"}
tuesday = {"work", "lunch", "movie"}

only_one_day = monday ^ tuesday
print("Only on one day:", sorted(only_one_day))
