# Convert between str, int and float
text_number = "42"
number = 7
text_decimal = "3.5"

as_int = int(text_number)      # "42" -> 42
as_str = str(number)           # 7 -> "7"
as_float = float(text_decimal) # "3.5" -> 3.5

print(as_int, type(as_int))
print(as_str, type(as_str))
print(as_float, type(as_float))
