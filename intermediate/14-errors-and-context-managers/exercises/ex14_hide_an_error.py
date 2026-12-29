# Returning True from __exit__ hides the error, so choose carefully
class IgnoreZeroDivision:
    def __enter__(self):
        return self

    def __exit__(self, error_type, error, traceback):
        return error_type is ZeroDivisionError   # True only for this error


with IgnoreZeroDivision():
    print(10 / 0)
print("The zero division was hidden")

try:
    with IgnoreZeroDivision():
        int("abc")
except ValueError:
    print("A ValueError still gets out")
