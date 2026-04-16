class Task:
    def __init__(self, title):
        self.title = title
        self.completed = False

    def complete(self):
        self.completed = True

    def show_task(self):
        status = "✔" if self.completed else "✘"
        print(self.title, "-", status)


class TodoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def complete_task(self, index):
        if index < len(self.tasks):
            self.tasks[index].complete()

    def show_tasks(self):
        print("Vazifalar:")
        for task in self.tasks:
            task.show_task()


def main():
    t1 = Task("Python o'rganish")
    t2 = Task("Mashq qilish")

    todo = TodoList()

    todo.add_task(t1)
    todo.add_task(t2)

    todo.complete_task(0)

    todo.show_tasks()


main()
