from functools import wraps


def is_positive(func):
    """Повертає True, якщо результат функції більший за 0, інакше False."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result > 0

    return wrapper