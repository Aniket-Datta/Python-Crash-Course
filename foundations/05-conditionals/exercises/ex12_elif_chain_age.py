# elif checks the next condition only if the ones above were False
age = 15

if age < 13:
    print("Age group: child")
elif age < 18:
    print("Age group: teen")
else:
    print("Age group: adult")
