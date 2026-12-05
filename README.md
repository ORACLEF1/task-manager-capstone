# Task Manager Capstone Project

## Architecture
- `models.py`: Defines `BaseTask` (encapsulation via properties, validation, `__str__`) and `UrgentTask` (inheritance, overridden `priority_label()` for polymorphism).
- `manager.py`: Defines `TaskManager` to store and manipulate tasks polymorphically.
- `main.py`: CLI entry point demonstrating input validation and `try`/`except` error handling.
- `test_manager.py`: Unit tests covering normal flow, polymorphism, and error conditions.

## Design Choices
- Used `@property` setters instead of public attributes so invalid titles or dates fail fast with `ValueError`.
- Overrode `priority_label()` in `UrgentTask` rather than branching on type strings in `TaskManager`.

## Execution Steps
Run demo:
```bash
python main.py