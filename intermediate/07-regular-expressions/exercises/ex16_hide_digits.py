# sub replaces every match with new text
import re

phone = "Call 98765-43210"   # a made-up number
print(re.sub(r"\d", "*", phone))   # Call *****-*****
