# A function can be defined inside another; it only exists in there
def make_tea():
    def boil(item):
        print(f"Boiling {item}")

    boil("water")
    boil("milk")
    print("Tea is ready")


make_tea()
