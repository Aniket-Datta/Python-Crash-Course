# Build initials from a full name with split and a joined f-string
name = "ada lovelace"
parts = name.split()
initials = ".".join(part[0].upper() for part in parts) + "."
print(initials)   # A.L.
