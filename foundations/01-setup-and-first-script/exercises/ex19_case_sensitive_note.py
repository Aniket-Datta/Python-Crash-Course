# Python is case-sensitive: print and Print are different names.
# Print("Hi")  <- NameError: name 'Print' is not defined
print("Print")  # "Print" inside quotes is just text, so this is fine
print("Hi")     # lowercase print() is the real function
