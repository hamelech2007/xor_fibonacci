def fibonacci(n: int) -> int:
    """Calculates the Nth fibonacci number."""
    if n == 1 or n == 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)
