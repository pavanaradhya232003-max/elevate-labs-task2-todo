import os

FILE_NAME = "tasks.txt"


def load_tasks():
    """Load tasks from the text file into a list."""
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        return [line.strip() for line in file if line.strip()]


def save_tasks(tasks):
    """Write the current list of tasks to the text file."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(f"{task}\n")


def view_tasks(tasks):
    """Display all saved tasks."""
    if not tasks:
        print("\nYour to-do list is empty.")
        return

    print("\n--- Your To-Do List ---")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")


def add_task(tasks):
    """Add a new task to the list and save it."""
    task = input("Enter the task: ").strip()
    if not task:
        print("Task cannot be empty.")
        return

    tasks.append(task)
    save_tasks(tasks)
    print(f"Added: '{task}'")


def remove_task(tasks):
    """Remove a task by its number and update the file."""
    if not tasks:
        print("\nNo tasks to remove.")
        return

    view_tasks(tasks)
    try:
        task_num = int(input("\nEnter the task number to remove: "))
        if 1 <= task_num <= len(tasks):
            removed = tasks.pop(task_num - 1)
            save_tasks(tasks)
            print(f"Removed: '{removed}'")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def main():
    tasks = load_tasks()

    while True:
        print("\n=== To-Do List Manager ===")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()