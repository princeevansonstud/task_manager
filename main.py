# main.py

# Import functions from task_manager.task_utils package
from task_utils import (
    add_task,
    mark_task_complete,
    view_pending_tasks,
    view_progress,
)
from validation import validate_choice, validate_task_title


def main():

    tasks = []

    while True:
        print("\nTask Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            title = input("Enter task title: ")

            if validate_task_title(title):
                add_task(tasks, title)

        elif choice == "2":

            view_pending_tasks(tasks)

            pending_tasks = [t for t in tasks if not t["complete"]]
            if len(pending_tasks) > 0:
                task_input = input("Enter task number to mark as complete: ")

                if task_input.isdigit():
                    mark_task_complete(tasks, int(task_input))
                else:
                    print("Error: Please enter a valid number.")

        elif choice == "3":
            view_pending_tasks(tasks)

        elif choice == "4":
            view_progress(tasks)

        elif choice == "5":
            print("Exiting the program...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
