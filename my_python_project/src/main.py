def greet(name: str) -> str:
    """Return a greeting message."""
    return f"Hello, {name}! Welcome to my Python project."


def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


def fibonacci(n: int) -> list[int]:
    """Return the first n Fibonacci numbers."""
    if n <= 0:
        return []
    sequence = [0, 1]
    for _ in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])
    return sequence[:n]


if __name__ == "__main__":
    print(greet("World"))
    print(f"3 + 5 = {add(3, 5)}")
    print(f"Fibonacci(10) = {fibonacci(10)}")
