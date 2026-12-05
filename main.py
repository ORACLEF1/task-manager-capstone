from manager import TaskManager
from models import BaseTask, UrgentTask


def run_demo() -> None:
    manager = TaskManager()
    entries = [
        ("normal", "Write capstone tests", "2026-12-10", ""),
        ("urgent", "Fix production outage", "2026-12-06", "oncall@example.com"),
        ("normal", "", "2026-12-10", ""),  # намеренная ошибка валидации
    ]

    for kind, title, due, contact in entries:
        try:
            task = (
                UrgentTask(title, due, contact)
                if kind == "urgent"
                else BaseTask(title, due)
            )
            manager.add_task(task)
        except ValueError as err:
            print(f"Skipped invalid task: {err}")

    try:
        manager.complete_task(1)
    except IndexError as err:
        print(f"Error completing task: {err}")

    for line in manager.list_tasks():
        print(line)


if __name__ == "__main__":
    run_demo()