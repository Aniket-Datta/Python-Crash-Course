# set() removes repeated values, so each one shows only once
favorite_languages = {
    "asha": "python",
    "ravi": "c",
    "meera": "python",
    "kabir": "go",
}

print("Languages mentioned:")
for language in sorted(set(favorite_languages.values())):
    print(language.title())
