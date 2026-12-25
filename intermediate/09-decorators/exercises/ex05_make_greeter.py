# The inner function remembers "word" after make_greeter ends: a closure
def make_greeter(word):
    def greeter(name):
        return f"{word}, {name}!"
    return greeter


hello = make_greeter("Hello")
namaste = make_greeter("Namaste")

print(hello("Asha"))     # Hello, Asha!
print(namaste("Ravi"))   # Namaste, Ravi!
