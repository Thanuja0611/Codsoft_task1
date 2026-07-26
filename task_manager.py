FILE_NAME = "tasks.txt"

def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")

def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks available.")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def add_task():
    tasks = load_tasks()
    task = input("Enter task: ")
    tasks.append(task)
    save_tasks(tasks)
    print("Task added.")

def update_task():
    tasks = load_tasks()
    view_tasks()

    if tasks:
        index = int(input("Task number: ")) - 1
        if 0 <= index < len(tasks):
            tasks[index] = input("New task: ")
            save_tasks(tasks)
            print("Task updated.")
        else:
            print("Invalid task number.")

def delete_task():
    tasks = load_tasks()
    view_tasks()

    if tasks:
        index = int(input("Task number: ")) - 1
        if 0 <= index < len(tasks):
            tasks.pop(index)
            save_tasks(tasks)
            print("Task deleted.")
        else:
            print("Invalid task number.")