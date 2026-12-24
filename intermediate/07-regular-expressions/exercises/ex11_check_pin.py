# fullmatch checks the whole text; {4} means exactly 4 times
import re

for pin in ["1234", "12345", "12a4"]:
    if re.fullmatch(r"\d{4}", pin):
        print(f"{pin} is a valid PIN")
    else:
        print(f"{pin} is not valid")
