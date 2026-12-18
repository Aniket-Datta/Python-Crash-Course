# Add pairs of text inputs, catching the ones that aren't numbers
# Simulated inputs instead of input():
pairs = [("4", "5"), ("10", "abc"), ("7", "3")]

for a, b in pairs:
    try:
        result = int(a) + int(b)
        print(f"{a} + {b} = {result}")
    except ValueError:
        print(f"Can't add '{a}' and '{b}': not both numbers.")
