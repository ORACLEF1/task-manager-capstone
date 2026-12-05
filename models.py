from datetime import datetime


class BaseTask:
    def __init__(self, title: str, due_date: str):
        self._title = ""
        self._due_date = None
        self._completed = False
        self.title = title
        self.due_date = due_date

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Title must be a non-empty string.")
        self._title = value.strip()

    @property
    def due_date(self) -> datetime:
        return self._due_date

    @due_date.setter
    def due_date(self, value: str) -> None:
        try:
            self._due_date = datetime.strptime(value, "%Y-%m-%d")
        except (TypeError, ValueError) as exc:
            raise ValueError("Due date must be in YYYY-MM-DD format.") from exc

    @property
    def completed(self) -> bool:
        return self._completed

    def mark_completed(self) -> None:
        self._completed = True

    def priority_label(self) -> str:
        return "Normal"

    def __str__(self) -> str:
        status = "DONE" if self._completed else "TODO"
        return f"[{status}] [{self.priority_label()}] {self._title} (due {self._due_date.strftime('%Y-%m-%d')})"


class UrgentTask(BaseTask):
    def __init__(self, title: str, due_date: str, escalation_contact: str):
        super().__init__(title, due_date)
        if not escalation_contact or not escalation_contact.strip():
            raise ValueError("Escalation contact is required for urgent tasks.")
        self._escalation_contact = escalation_contact.strip()

    def priority_label(self) -> str:
        return f"URGENT -> {self._escalation_contact}"