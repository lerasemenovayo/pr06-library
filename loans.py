"""Операції з формулярами системи «Бібліотека коледжу»."""


def is_overdue(planned_day, actual_day):
    """Перевіряє, чи повернено примірник пізніше планової дати."""
    return actual_day > planned_day


def overdue_days(planned_day, actual_day):
    """Повертає кількість днів прострочення."""
    if is_overdue(planned_day, actual_day):
        return actual_day - planned_day
    return 0
