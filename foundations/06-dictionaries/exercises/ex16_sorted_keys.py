# sorted() loops through the keys in A-Z order
favorite_languages = {"ravi": "c", "meera": "go", "asha": "python"}

for name in sorted(favorite_languages.keys()):
    print(f"{name.title()}, thanks for answering!")
