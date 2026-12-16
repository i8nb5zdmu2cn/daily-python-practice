"""Day 16: two pointers — find a pair with a target sum in a sorted list.

Keep one pointer at each end. If the pair sum is too small, move the left
pointer right to increase it; if too large, move the right pointer left.
Each step discards one element, so the search is O(n) with O(1) extra space.
Run: python3 day-16/two_pointers.py
"""


def two_sum_sorted(nums, target):
    """Return indices (i, j), i < j, with nums[i] + nums[j] == target.

    ``nums`` must be sorted in non-decreasing order. Return None if no
    such pair exists.
    """
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return (left, right)
        if total < target:
            left += 1
        else:
            right -= 1
    return None


if __name__ == "__main__":
    nums = [1, 2, 4, 7, 11, 15]
    assert two_sum_sorted(nums, 9) == (1, 3)
    assert two_sum_sorted(nums, 2) is None
    assert two_sum_sorted(nums, 26) == (4, 5)
    assert two_sum_sorted([], 0) is None
    assert two_sum_sorted([3, 3], 6) == (0, 1)
    assert two_sum_sorted([-5, -1, 0, 4], -1) == (0, 3)
    print("All tests passed.")
    print("pair for target 9:", two_sum_sorted(nums, 9))
