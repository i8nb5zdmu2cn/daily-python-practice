"""Coin change: fewest coins for an amount (unbounded coins).

Classic DP where greedy fails (coins [1, 3, 4], amount 6: greedy
takes 4+1+1, optimal is 3+3). Returns -1 when impossible. O(amount * coins).
"""


def coin_change(coins, amount):
    inf = amount + 1
    dp = [0] + [inf] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != inf else -1


if __name__ == "__main__":
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([1, 3, 4], 6) == 2
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0
    print("All tests passed.")
    print("coins [1, 2, 5], amount 11 ->", coin_change([1, 2, 5], 11), "coins")
