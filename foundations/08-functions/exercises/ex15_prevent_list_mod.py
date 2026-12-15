# Pass a copy with [:] so the function can't change your original list
def print_models(unprinted, completed):
    while unprinted:
        design = unprinted.pop()
        completed.append(design)


unprinted_designs = ["phone case", "robot", "keychain"]
completed_models = []

print_models(unprinted_designs[:], completed_models)

print("Original (unchanged):", unprinted_designs)
print("Completed:", completed_models)
