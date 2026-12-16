# Clean up messy input: strip spaces and lowercase it
raw = "  AnIkEt_D  "
username = raw.strip().lower()

print(f"Before: [{raw}]")
print(f"After:  [{username}]")
