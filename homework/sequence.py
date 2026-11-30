def fibonacci_generator():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

def get_fibonacci(n: int) -> list:
    if n < 0:
        raise ValueError("N must be non-negative")
    if n == 0:
        return []

    gen = fibonacci_generator()
    return [next(gen) for _ in range(n)]
