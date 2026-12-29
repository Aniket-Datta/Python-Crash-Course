# A dictionary is a folder, None is a file
tree = {
    "school": {
        "maths": {"notes.txt": None},
        "art": {},
        "timetable.txt": None,
    },
    "readme.txt": None,
}


def show(folder, depth=0):
    for name, content in folder.items():
        print("    " * depth + name)
        if content is not None:
            show(content, depth + 1)   # go one level deeper


show(tree)
