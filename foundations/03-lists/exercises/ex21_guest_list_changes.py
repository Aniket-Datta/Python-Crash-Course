# Change a guest list step by step
guests = ["Asha", "Ravi", "Meera"]
print("Invited:", guests)

# Ravi cancels, so replace him
print(f"{guests[1]} can't come.")
guests[1] = "Dev"
print("Updated:", guests)

# Two more friends can come
guests.append("Sana")
guests.append("Kabir")
print("Final:", guests)
