tasks = []

def display_options():
    print("\n===== My To-Do List =====")
    print("a) Show All Tasks")
    print("b) Add New Task")
    print("c) Delete a Task")
    print("d) Quit")

def show_tasks():
    if not tasks:
        print("No tasks to show!")
    else:
        print("\nYour Tasks:")
        for index, item in enumerate(tasks, start=1):
            print(f"{index}. {item}")

def add_task():
    new_task = input("Type the task you want to add: ").strip()
    if new_task:
        tasks.append(new_task)
        print(f"Added: '{new_task}'")
    else:
        print("Task can't be empty!")

def delete_task():
    try:
        num = int(input("Enter the task number to delete: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            print(f"Deleted: '{removed}'")
        else:
            print("That task number doesn't exist.")
    except ValueError:
        print("Please enter a valid number.")


while True:
    display_options()
    user_input = input("Choose an option (a/b/c/d): ").lower()

    if user_input == 'a':
        show_tasks()
    elif user_input == 'b':
        add_task()
    elif user_input == 'c':
        delete_task()
    elif user_input == 'd':
        print("Exiting the To-Do List. Goodbye!")
        break
    else:
        print("Invalid input! Please choose from the menu.")
