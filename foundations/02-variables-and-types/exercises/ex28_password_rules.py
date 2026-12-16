# len() counts characters; .islower() is True if all letters are lowercase
password = "python123"

long_enough = len(password) >= 8
has_uppercase = not password.islower()

print("Password:", password)
print("At least 8 characters:", long_enough)
print("Has an uppercase letter:", has_uppercase)
