# Draw a box of "*" with a centered title inside
title = "Python Log"
width = 24

print("*" * width)
print(f"*{title:^{width - 2}}*")   # - 2 leaves room for the side stars
print("*" * width)
