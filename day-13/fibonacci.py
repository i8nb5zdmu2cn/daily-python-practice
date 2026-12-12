"""Day 13: recursion — Fibonacci numbers and factorial.

Uses memoised recursion for Fibonacci and plain recursion for factorial.
Run: python3 day-13/fibonacci.py
"""


def fibonacci(n, _memo=None):
    """Return the n-th Fibonacci number (0-indexed) using memoised recursion."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if _memo is None:
        _memo = {0: 0, 1: 1}
    if n not in _memo:
        _memo[n] = fibonacci(n - 1, _memo) + fibonacci(n - 2, _memo)
    return _memo[n]


def factorial(n):
    """Return n! using plain recursion."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


if __name__ == "__main__":
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(2) == 1
    assert fibonacci(10) == 55
    assert fibonacci(20) == 6765
    assert factorial(0) == 1
    assert factorial(5) == 120
    assert factorial(10) == 3628800
    print("All tests passed.")
    print("fib(10) =", fibonacci(10), ", 10! =", factorial(10))
