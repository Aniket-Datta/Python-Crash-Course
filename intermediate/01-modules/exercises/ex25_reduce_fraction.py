# math.gcd reduces a fraction to its simplest form
import math

num, den = 24, 36
g = math.gcd(num, den)
print(f"{num // g}/{den // g}")   # 2/3
