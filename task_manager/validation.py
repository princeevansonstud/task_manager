from datetime import datetime


def validate_task_title(title):
    # Rubric Requirement: Check for if len()
    if len(title.strip()) == 0:
        return False
    return True


def validate_task_description(description):
    if len(description.strip()) == 0:
        return False
    return True


def validate_due_date(due_date):
    if len(due_date.strip()) == 0:
        return False
    try:
        # Validates standard YYYY-MM-DD format
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
        return True
    except ValueError:
        return False
