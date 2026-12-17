"""Day 17: Dynamic programming intro - climbing stairs.

You can climb 1 or 2 steps at a time. How many distinct ways
are there to reach the top of an n-step staircase?

ways(n) = ways(n-1) + ways(n-2), with ways(0) = ways(1) = 1.
Bottom-up DP keeps only the last two values: O(n) time, O(1) space.
"""


def climb_stairs(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    prev, curr = 1, 1  # ways(0), ways(1)
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr if n >= 1 else prev


if __name__ == "__main__":
    assert climb_stairs(0) == 1
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(5) == 8
    assert climb_stairs(10) == 89
    print("All tests passed")
