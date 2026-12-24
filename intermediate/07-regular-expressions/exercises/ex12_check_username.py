# \w is a letter, digit or underscore; {3,8} means 3 to 8 of them
import re

for name in ["asha_01", "al", "ravi kumar", "programmer"]:
    if re.fullmatch(r"\w{3,8}", name):
        print(f"{name}: accepted")
    else:
        print(f"{name}: rejected")
