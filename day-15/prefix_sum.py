"""Day 15: prefix sums — answer range-sum queries in O(1).

Build a prefix array where prefix[i] is the sum of the first i numbers.
The sum of nums[left:right + 1] is then prefix[right + 1] - prefix[left],
so each query is a single subtraction after one O(n) preprocessing pass.
Run: python3 day-15/prefix_sum.py
"""


def build_prefix(nums):
    """Return prefix sums with a leading 0: prefix[i] = sum(nums[:i])."""
    prefix = [0]
    for value in nums:
        prefix.append(prefix[-1] + value)
    return prefix


def range_sum(prefix, left, right):
    """Return sum of the original nums[left:right + 1] (inclusive)."""
    if left < 0 or right >= len(prefix) - 1 or left > right:
        raise IndexError("range out of bounds")
    return prefix[right + 1] - prefix[left]


if __name__ == "__main__":
    nums = [2, -1, 3, 5, -2, 4]
    prefix = build_prefix(nums)
    assert prefix == [0, 2, 1, 4, 9, 7, 11]
    assert range_sum(prefix, 0, 5) == 11
    assert range_sum(prefix, 1, 3) == 7
    assert range_sum(prefix, 4, 4) == -2
    assert range_sum(prefix, 0, 0) == 2
    assert build_prefix([]) == [0]
    print("All tests passed.")
    print("sum of nums[1:4] =", range_sum(prefix, 1, 3))
