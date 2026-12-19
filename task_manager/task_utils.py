
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

tasks = []


def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)

    except ValueError as error:
        print(error)
        return

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


def mark_task_as_complete(index, tasks=tasks):
    if index < 1 or index > len(tasks):
        print("Invalid task number.")
        return

    if tasks[index - 1]["completed"]:
        print("Task is already complete.")
        return

    tasks[index - 1]["completed"] = True
    print("Task marked as complete!")


def view_pending_tasks(tasks=tasks):
    found = False

    for index, task in enumerate(tasks, start=1):
        if not task["completed"]:
            print(f"{index}. {task['title']} - {task['description']} - Due: {task['due_date']}")
            found = True

    if not found:
        print("No pending tasks.")


def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0

    completed_tasks = 0

    for task in tasks:
        if task["completed"]:
            completed_tasks += 1

    progress = (completed_tasks / len(tasks)) * 100
    return progress
