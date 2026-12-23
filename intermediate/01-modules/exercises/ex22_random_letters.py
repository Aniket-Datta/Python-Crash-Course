# Combine the random and string modules to build a 5-letter code
import random
import string

code = "".join(random.choice(string.ascii_uppercase) for _ in range(5))
print(code)   # e.g. KWMTZ (varies each run)
