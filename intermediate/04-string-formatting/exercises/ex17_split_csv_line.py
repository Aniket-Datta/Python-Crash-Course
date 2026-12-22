# split(",") breaks a comma-separated line into fields
line = "apple,banana,cherry"
fields = line.split(",")

for field in fields:
    print(field)
