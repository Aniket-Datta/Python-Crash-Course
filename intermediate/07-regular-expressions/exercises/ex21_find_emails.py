# [\w.]+ is letters, digits, underscores or dots, on both sides of the @
import re

text = "Write to asha@example.com or ravi.k@example.org today"
emails = re.findall(r"[\w.]+@[\w.]+", text)

for email in emails:
    print(email)
