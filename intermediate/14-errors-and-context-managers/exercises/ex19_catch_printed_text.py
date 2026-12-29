# redirect_stdout sends printed text into a StringIO instead of the screen
import io
from contextlib import redirect_stdout


def greet(name):
    print(f"Hello, {name}!")


output = io.StringIO()
with redirect_stdout(output):
    greet("Asha")      # nothing appears on the screen
    greet("Ravi")

text = output.getvalue()
print("Lines caught:", len(text.splitlines()))   # 2
print(text.upper())
