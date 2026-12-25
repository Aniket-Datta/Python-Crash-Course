# nonlocal lets the inner function change a variable of the outer one
def make_counter():
    count = 0

    def add_one():
        nonlocal count
        count += 1
        return count
    return add_one


counter = make_counter()
print(counter())   # 1
print(counter())   # 2

other = make_counter()
print(other())     # 1  - each counter keeps its own count
