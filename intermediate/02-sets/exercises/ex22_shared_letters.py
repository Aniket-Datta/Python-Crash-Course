# Turn two words into sets of letters and intersect them
a = set("python")
b = set("typing")
print(sorted(a & b))   # letters in both words: ['n', 'p', 't', 'y']
