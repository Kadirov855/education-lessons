import json

def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

tasks = load_tasks()

while True:
    command = input("Buyruq (add/remove/show/exit): ")
    if command == "add":
        tasks.append(input("Vazifa: "))
        save_tasks(tasks)
    elif command == "remove":
        task = input("O'chiriladigan vazifa: ")
        if task in tasks:
            tasks.remove(task)
            save_tasks(tasks)
        else:
            print("Vazifa topilmadi")
    elif command == "show":
        for i, task in enumerate(tasks):
            print(f"{i+1}. {task}")
    elif command == "exit":
        break