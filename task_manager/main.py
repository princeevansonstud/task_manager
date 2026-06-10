from task_manager.task_utils import (
    add_task,
    calculate_progress,
    mark_task_as_complete,
    tasks,
    view_pending_tasks,
)
from task_manager.validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)


def main():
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
            if not validate_task_title(title):
                print("Invalid title.")
                continue

            description = input("Enter task description: ")
            if not validate_task_description(description):
                print("Invalid description.")
                continue

            due_date = input("Enter due date (YYYY-MM-DD): ")
            if not validate_due_date(due_date):
                print("Invalid date format.")
                continue

            add_task(title, description, due_date)

        elif choice == "2":
            view_pending_tasks()
            pending_exists = [t for t in tasks if not t["complete"]]
            if len(pending_exists) > 0:
                idx_input = input("Enter task number to mark as complete: ")
                if idx_input.isdigit():
                    mark_task_as_complete(int(idx_input))
                else:
                    print("Error: Please enter a valid number.")

        elif choice == "3":
            view_pending_tasks()

        elif choice == "4":
            calculate_progress()

        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
