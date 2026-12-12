# get(key, default) gives the default if the key is missing (no crash)
settings = {"theme": "dark"}

print("Theme:", settings.get("theme", "light"))
print("Language:", settings.get("language", "English"))
