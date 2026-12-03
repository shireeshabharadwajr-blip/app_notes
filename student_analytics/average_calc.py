import functools
import statistics


def calculate_average(marks):
    """Calculates the mean average using the statistics module."""
    return statistics.mean(marks)


def calculate_total(marks):
    """Calculates total marks using functools.reduce()."""
    return functools.reduce(lambda acc, mark: acc + mark, marks, 0)