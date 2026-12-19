
from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    if not validate_task_title(title):
        print("Invalid task title. Title cannot be empty.")
        return

    if not validate_task_description(description):
        print("Invalid task description. Description cannot be empty.")
        return

    if not validate_due_date(due_date):
        print("Invalid due date. Use YYYY-MM-DD format.")
        return

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if index < 1 or index > len(tasks):
        print("Invalid task number.")
        return

    if tasks[index - 1]["completed"]:
        print("Task is already complete.")
        return

    tasks[index - 1]["completed"] = True
    print("Task marked as complete!")


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    found = False

    for index, task in enumerate(tasks, start=1):
        if not task["completed"]:
            print(f"{index}. {task['title']} - {task['description']} - Due: {task['due_date']}")
            found = True

    if not found:
        print("No pending tasks.")


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0

    completed_tasks = 0

    for task in tasks:
        if task["completed"]:
            completed_tasks += 1

    progress = (completed_tasks / len(tasks)) * 100

    return progress
