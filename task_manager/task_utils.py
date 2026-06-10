from datetime import datetime
from task_manager.validation import validate_task_title


tasks = []


def add_task(title, description="", due_date=""):

    new_task = {
        "title": title.strip(),
        "description": description,
        "due_date": due_date,
        "complete": False,
    }
    tasks.append(new_task)
    print("Task added successfully!")


def mark_task_as_complete(index, tasks=tasks):

    list_index = index - 1

    if 0 <= list_index < len(tasks):
        tasks[list_index]["complete"] = True
        print("Task marked as complete!")
    else:
        print("Error: Invalid task index.")


def view_pending_tasks(tasks=tasks):

    pending = [t for t in tasks if not t["complete"]]

    if len(pending) == 0:
        print("No working currently.")
        return

    print("\n--- Pending Tasks ---")

    for idx, task in enumerate(tasks, start=1):
        if not task["complete"]:
            print(f"{idx}. {task['title']}")


def calculate_progress(tasks=tasks):
    total = len(tasks)
    if total == 0:
        progress = 0.0
    else:
        completed = len([t for t in tasks if t["complete"]])
        progress = (completed / total) * 100

    print(f"Current Progress: {progress:.1f}%")
    return progress
