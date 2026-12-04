"""Day 4: 二分查找 (binary search)

在已排序的列表中查找目标值，返回它的下标；找不到返回 -1。

每次取中间元素比较：目标更小就只看左半边，更大就只看右半边，
每步排除一半元素，时间复杂度 O(log n)，比线性查找 O(n) 快得多。
前提是列表已按升序排好，否则结果不可靠。
"""


def binary_search(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def binary_search_recursive(nums: list[int], target: int, lo: int = 0, hi: int | None = None) -> int:
    if hi is None:
        hi = len(nums) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if nums[mid] == target:
        return mid
    if nums[mid] < target:
        return binary_search_recursive(nums, target, mid + 1, hi)
    return binary_search_recursive(nums, target, lo, mid - 1)


if __name__ == "__main__":
    assert binary_search([1, 3, 5, 7, 9, 11], 7) == 3
    assert binary_search([1, 3, 5, 7, 9, 11], 1) == 0
    assert binary_search([1, 3, 5, 7, 9, 11], 11) == 5
    assert binary_search([1, 3, 5, 7, 9, 11], 4) == -1
    assert binary_search([1, 3, 5, 7, 9, 11], 0) == -1
    assert binary_search([1, 3, 5, 7, 9, 11], 12) == -1
    assert binary_search([], 1) == -1
    assert binary_search([42], 42) == 0
    assert binary_search([42], 7) == -1
    assert binary_search_recursive([1, 3, 5, 7, 9, 11], 9) == 4
    assert binary_search_recursive([1, 3, 5, 7, 9, 11], 2) == -1
    assert binary_search_recursive([], 1) == -1

    print("All tests passed.")
    print("search 7 in [1, 3, 5, 7, 9, 11]:", binary_search([1, 3, 5, 7, 9, 11], 7))
    print("search 4 in [1, 3, 5, 7, 9, 11]:", binary_search([1, 3, 5, 7, 9, 11], 4))
