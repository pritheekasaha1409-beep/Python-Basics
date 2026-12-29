FILE = "tasks.txt"

# Function to load tasks from the file
def load_tasks():
    try:
        with open(FILE, encoding = "utf-8") as f:
            return f.read().splitlines()
    except FileNotFoundError:
        return []

# Function to save the required tasks to a file
def save_tasks(tasks):
    with open(FILE, "w", encoding = "utf-8") as f:
        f.write("\n".join(tasks))

# Function to show the leftover tasks
def show_tasks(tasks):
    if not tasks:
        print("All tasks are completed! Lucky you.")
    for i, task in enumerate (tasks, 1):
        print(f"{i}. {task}")

# Function to accomplish all the required tasks
def todo_tasks():
    tasks = load_tasks()
    while True:
        print("\n-----------------MENU------------------\n")
        print("\n1. View the tasks\n2. Add a task\n3. Delete a task\n0. Exit\n")
        choice = input("Enter your choice: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            task = input("New task: ").strip()
            if task:
                tasks.append(task)
                save_tasks(tasks)
        elif choice == "3":
            show_tasks(tasks)
            try:
                number = int(input("Task number to delete: "))
            except ValueError:
                number = 0
            if 1 <= number <= len(tasks):
                tasks.pop(number - 1)
                save_tasks(tasks)
            else:
                print("Invalid number!")
        elif choice == "0":
            break
        else:
            print("Invalid choice!")

todo_tasks()
