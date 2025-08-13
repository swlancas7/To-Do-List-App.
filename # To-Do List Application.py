# To-Do List Application
# A simple CLI application to manage tasks using a Python list for storage.

def display_menu():
    """Display the main menu options."""
    print("\n=== To-Do List Application ===")
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Delete a task")
    print("4. Quit")
    print("=============================")

def add_task(tasks):
    """Add a new task to the task list."""
    task = input("Enter the task: ").strip()
    if task:
        tasks.append(task)
        print(f"Task '{task}' added successfully!")
    else:
        print("Error: Task cannot be empty.")

def view_tasks(tasks):
    """Display all tasks in the list with indices."""
    if not tasks:
        print("No tasks to display.")
    else:
        print("\nYour Tasks:")
        for idx, task in enumerate(tasks, 1):
            print(f"{idx}. {task}")

def delete_task(tasks):
    """Delete a task from the list by index."""
    view_tasks(tasks)  # Show tasks to help user choose
    if tasks:
        try:
            index = int(input("Enter the task number to delete: ")) - 1
            if 0 <= index < len(tasks):
                removed_task = tasks.pop(index)
                print(f"Task '{removed_task}' deleted successfully!")
            else:
                print("Error: Invalid task number.")
        except ValueError:
            print("Error: Please enter a valid number.")

def main():
    """Main function to run the To-Do List Application."""
    tasks = []  # List to store tasks
    
    while True:
        display_menu()
        try:
            choice = input("Select an option (1-4): ").strip()
            if choice == "1":
                add_task(tasks)
            elif choice == "2":
                view_tasks(tasks)
            elif choice == "3":
                delete_task(tasks)
            elif choice == "4":
                print("Thank you for using the To-Do List Application. Goodbye!")
                break
            else:
                print("Error: Please select a valid option (1-4).")
        except KeyboardInterrupt:
            print("\nProgram interrupted. Exiting gracefully...")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
        finally:
            print()  # Print a newline for better formatting

if __name__ == "__main__":
    main()