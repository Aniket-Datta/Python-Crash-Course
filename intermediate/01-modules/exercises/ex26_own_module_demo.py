# The __main__ guard runs the demo only when this file is run directly,
# not when it is imported into another file.
def add(a, b):
    return a + b


def rectangle_area(width, height):
    return width * height


if __name__ == "__main__":
    print(add(2, 3))              # 5
    print(rectangle_area(4, 5))   # 20
