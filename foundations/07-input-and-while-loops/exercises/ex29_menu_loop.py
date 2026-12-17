# A tiny menu program managing a to-do list
# Simulated choices instead of input():
choices = ["add", "add", "show", "quit"]
items_to_add = ["buy milk", "call Ravi"]
choice_index = 0
add_index = 0
todo = []

while True:
    choice = choices[choice_index]
    choice_index += 1

    if choice == "add":
        task = items_to_add[add_index]
        add_index += 1
        todo.append(task)
        print(f"Added: {task}")
    elif choice == "show":
        print("To-do list:")
        for task in todo:
            print(f"- {task}")
    elif choice == "quit":
        print("Goodbye!")
        break
