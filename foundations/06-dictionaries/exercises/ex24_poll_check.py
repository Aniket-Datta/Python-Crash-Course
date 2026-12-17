# Thank people who took the poll, invite those who didn't
responses = {"asha": "python", "ravi": "c"}
people = ["asha", "ravi", "meera", "dev"]

for person in people:
    if person in responses:
        print(f"Thank you for taking the poll, {person.title()}!")
    else:
        print(f"{person.title()}, please take our poll!")
