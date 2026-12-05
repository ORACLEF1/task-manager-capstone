from typing import List
from models import BaseTask


class TaskManager:
    def __init__(self):
        self._tasks: List[BaseTask] = []

    def add_task(self, task: BaseTask) -> None:
        if not isinstance(task, BaseTask):
            raise TypeError("Task must be an instance of BaseTask.")
        self._tasks.append(task)

    def complete_task(self, index: int) -> None:
        if index < 0 or index >= len(self._tasks):
            raise IndexError("Task index out of range.")
        self._tasks[index].mark_completed()

    def list_tasks(self) -> List[str]:
        return [str(task) for task in self._tasks]