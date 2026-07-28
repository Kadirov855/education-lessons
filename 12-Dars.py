import json

# 1-QISM: Bitta vazifa uchun blueprint
class Task:
    def __init__(self, text, done=False):
        self.text = text
        self.done = done

    def mark_done(self):
        self.done = True

    def __str__(self):
        status = "✓" if self.done else " "
        return f"[{status}] {self.text}"

    def to_dict(self):
        return {"text": self.text, "done": self.done}


# 2-QISM: Ro'yxatni va fayllarni boshqaruvchi klass
class TaskList:
    def __init__(self):
        self.tasks = []

    def add(self, text):
        self.tasks.append(Task(text))

    def remove(self, text):
        for task in self.tasks:
            if task.text == text:
                self.tasks.remove(task)
                return True
        return False

    def show(self):
        for i, task in enumerate(self.tasks):
            print(f"{i+1}. {task}")

    def save(self, filename="tasks.json"):
        with open(filename, "w") as file:
            json.dump([task.to_dict() for task in self.tasks], file)

    def load(self, filename="tasks.json"):
        try:
            with open(filename, "r") as file:
                data = json.load(file)
                self.tasks = [Task(item["text"], item["done"]) for item in data]
        except FileNotFoundError:
            self.tasks = []


# 3-QISM: Dasturni konsolda ishlatadigan sikl
my_list = TaskList()
my_list.load()

while True:
    command = input("Command (add/done/remove/show/exit): ")
    if command == "add":
        my_list.add(input("Task: "))
        my_list.save()
    elif command == "done":
        my_list.show()
        index = int(input("Task number to mark done: ")) - 1
        my_list.tasks[index].mark_done()
        my_list.save()
    elif command == "remove":
        text = input("Task to remove: ")
        if my_list.remove(text):
            my_list.save()
        else:
            print("Task not found")
    elif command == "show":
        my_list.show()
    elif command == "exit":
        break