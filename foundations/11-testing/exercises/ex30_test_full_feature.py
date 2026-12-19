# A small to-do list class with four tests covering all its behavior
class TodoList:
    def __init__(self):
        self.tasks = []
        self.done = []

    def add(self, task):
        self.tasks.append(task)

    def complete(self, task):
        if task in self.tasks:
            self.tasks.remove(task)
            self.done.append(task)

    def remaining(self):
        return len(self.tasks)


def test_starts_empty():
    todo = TodoList()
    assert todo.remaining() == 0


def test_add_tasks():
    todo = TodoList()
    todo.add("wash")
    todo.add("cook")
    assert todo.remaining() == 2


def test_complete_task():
    todo = TodoList()
    todo.add("wash")
    todo.complete("wash")
    assert todo.remaining() == 0
    assert "wash" in todo.done


def test_complete_unknown_task():
    todo = TodoList()
    todo.add("wash")
    todo.complete("fly")  # not on the list, nothing happens
    assert todo.remaining() == 1


if __name__ == "__main__":
    test_starts_empty()
    test_add_tasks()
    test_complete_task()
    test_complete_unknown_task()
    print("4 tests passed")
