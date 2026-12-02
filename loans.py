"""Операції з формулярами системи «Бібліотека коледжу»."""

import config


def is_overdue(planned_day, actual_day):
    """Перевіряє, чи повернено примірник пізніше планової дати."""
    return actual_day > planned_day


def overdue_days(planned_day, actual_day):
    """Повертає кількість днів прострочення."""
    if is_overdue(planned_day, actual_day):
        return actual_day - planned_day
    return 0


def planned_return_day(issue_day):
    """Повертає номер дня планового повернення примірника."""
    return issue_day + config.LOAN_DAYS
