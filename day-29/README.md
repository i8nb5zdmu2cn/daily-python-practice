# Day 29: 0/1 Knapsack

Dynamic programming (building on Day 17): `dp[c]` is the best value for
capacity `c`, and scanning capacities backwards stops an item from being
taken twice. A second version also reconstructs which items were chosen.
Runs in O(items * capacity).

Run: `python3 day-29/knapsack.py`
