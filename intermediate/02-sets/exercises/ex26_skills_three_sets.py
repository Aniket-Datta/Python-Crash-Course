# Set maths chains across more than two sets
alice = {"python", "sql", "excel"}
bob = {"python", "java", "sql"}
carol = {"python", "sql", "go"}
print("Known by all:", alice & bob & carol)          # {'python', 'sql'}
print("Known by anyone:", sorted(alice | bob | carol))
