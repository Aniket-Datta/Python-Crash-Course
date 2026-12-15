# A function can change the lists you pass to it
def print_models(unprinted, completed):
    while unprinted:
        design = unprinted.pop()
        print(f"Printing model: {design}")
        completed.append(design)


def show_completed(completed):
    print("Completed models:")
    for model in completed:
        print(f"- {model}")


unprinted_designs = ["phone case", "robot", "keychain"]
completed_models = []

print_models(unprinted_designs, completed_models)
show_completed(completed_models)
print("Left to print:", unprinted_designs)
