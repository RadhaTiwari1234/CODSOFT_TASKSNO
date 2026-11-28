# ==================================
# CODSOFT TASK 1 - TO DO LIST
# ==================================

tasks = []


# Add a new task
def add_task():
    task_name = input("Enter your task: ")

    if task_name.strip() == "":
        print("Task cannot be empty!")
        return

    task = {
        "name": task_name,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


# View all tasks
def view_tasks():
    if not tasks:
        print("\nNo tasks available!")
        return

    print("\n========== YOUR TASKS ==========")

    for i, task in enumerate(tasks, start=1):

        if task["completed"]:
            status = "Completed"
        else:
            status = "Pending"

        print(f"{i}. {task['name']} - {status}")


# Update a task
def update_task():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("\nEnter task number to update: "))

        if 1 <= number <= len(tasks):
            new_name = input("Enter new task name: ")

            if new_name.strip():
                tasks[number - 1]["name"] = new_name
                print("Task updated successfully!")
            else:
                print("Task name cannot be empty!")

        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# Mark task as completed
def complete_task():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("\nEnter task number to complete: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            print("Task marked as completed!")

        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# Delete a task
def delete_task():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("\nEnter task number to delete: "))

        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            print(f"{removed['name']} deleted successfully!")

        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# Main application
while True:

    print("\n========== TO-DO LIST ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Complete Task")
    print("5. Delete Task")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        update_task()

    elif choice == "4":
        complete_task()

    elif choice == "5":
        delete_task()

    elif choice == "6":
        print("Thank you for using To-Do List!")
        break

    else:
        print("Invalid choice! Please try again.")