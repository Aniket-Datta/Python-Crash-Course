# Summarise numbers with the statistics module and built-ins
from statistics import mean, median

scores = [12, 7, 19, 7, 25]
print("Mean:", mean(scores))               # 14
print("Median:", median(scores))           # 12
print("Range:", max(scores) - min(scores)) # 18
