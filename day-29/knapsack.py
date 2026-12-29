"""Day 29: 0/1 knapsack with dynamic programming.

Each item is taken at most once. dp[c] holds the best value achievable
with capacity c; iterating capacities backwards ensures an item is not
counted twice within its own round. Builds on Day 17's DP intro.
Runs in O(items * capacity).
"""


def knapsack(weights, values, capacity: int) -> int:
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length")
    dp = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for c in range(capacity, weight - 1, -1):
            dp[c] = max(dp[c], dp[c - weight] + value)
    return dp[capacity]


def knapsack_items(weights, values, capacity: int) -> list:
    """Return the indices of one optimal selection."""
    n = len(weights)
    table = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = weights[i - 1], values[i - 1]
        for c in range(capacity + 1):
            table[i][c] = table[i - 1][c]
            if w <= c:
                table[i][c] = max(table[i][c], table[i - 1][c - w] + v)
    chosen, c = [], capacity
    for i in range(n, 0, -1):
        if table[i][c] != table[i - 1][c]:
            chosen.append(i - 1)
            c -= weights[i - 1]
    return sorted(chosen)


if __name__ == "__main__":
    weights = [1, 3, 4, 5]
    values = [1, 4, 5, 7]
    assert knapsack(weights, values, 7) == 9       # items 1 and 2 (3+4)
    assert knapsack_items(weights, values, 7) == [1, 2]
    assert knapsack(weights, values, 0) == 0
    assert knapsack([], [], 10) == 0
    assert knapsack([10], [5], 3) == 0             # too heavy to take
    assert knapsack([2, 2], [3, 3], 4) == 6
    print("All tests passed")
