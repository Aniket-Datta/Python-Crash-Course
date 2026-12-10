# Remove text from the start or end of a string (Python 3.9+)
url = "https://python.org"
filename = "notes.txt"

print(url.removeprefix("https://"))  # cut from the start
print(filename.removesuffix(".txt"))  # cut from the end
