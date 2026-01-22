tasks = {}

def add_task(tasks):
    task_name = input("Enter task name: ").strip().lower()

    if task_name == "":
        print("Task name cannot be empty.")
        return

    if task_name in tasks:
        print("Task already exists!")
    else:
        tasks[task_name] = "Pending"
        print("Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    print("\n--- Task List ---")
    for task, status in tasks.items():
        print(f"{task.title()} - Status: {status}")
    print("-----------------\n")


def mark_task_done(tasks):
    task_name = input("Enter task name to mark as done: ").strip().lower()

    if task_name in tasks:
        tasks[task_name] = "Completed"
        print("Task marked as completed!")
    else:
        print("Task not found.")


def menu():
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Done")
    print("4. Exit")


def main():
    while True:
        menu()
        choice = input("Choose option: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_task_done(tasks)
        elif choice == "4":
            print("Exiting Task Manager...")
            break
        else:
            print("Invalid option. Please choose 1, 2, 3, or 4.")


main()
