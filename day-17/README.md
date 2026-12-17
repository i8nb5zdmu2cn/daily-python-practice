# Day 17: Dynamic Programming

Climbing stairs: 1 or 2 steps at a time, count distinct ways to the top.

- Recurrence: `ways(n) = ways(n-1) + ways(n-2)`
- Bottom-up DP with rolling variables
- Time O(n), space O(1)

Run: `python3 day-17/dynamic_programming.py`
