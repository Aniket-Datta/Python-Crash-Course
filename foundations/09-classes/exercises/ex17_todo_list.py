class TodoList:
    def __init__(self, owner):
        self.owner = owner
        self.tasks = []

    def add(self, task):
        self.tasks.append({"task": task, "done": False})
        print("Added:", task)

    def complete(self, task):
        for item in self.tasks:
            if item["task"] == task:
                item["done"] = True
                print("Completed:", task)
                return
        print("Not found:", task)

    def show(self):
        print(self.owner + "'s todos:")
        for item in self.tasks:
            mark = "x" if item["done"] else " "
            print(f" [{mark}] {item['task']}")


todo = TodoList("Asha")
todo.add("read lesson")
todo.add("write code")
todo.complete("read lesson")
todo.show()
