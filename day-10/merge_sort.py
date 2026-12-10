"""Day 10: merge sort.

A classic divide-and-conquer sort: split the list in half, sort each
half recursively, then merge the two sorted halves. Returns a new
sorted list and leaves the input unchanged. Self-test with asserts.
"""


def _merge(left, right):
    """Merge two sorted lists into one sorted list."""
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def merge_sort(values):
    """Return a new list with the values in ascending order."""
    if len(values) <= 1:
        return list(values)
    mid = len(values) // 2
    left = merge_sort(values[:mid])
    right = merge_sort(values[mid:])
    return _merge(left, right)


if __name__ == "__main__":
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([3, 1, 2]) == [1, 2, 3]
    assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert merge_sort([1, 2, 3]) == [1, 2, 3]
    assert merge_sort([2, 1, 2, 1]) == [1, 1, 2, 2]
    assert merge_sort([-3, 0, -1, 5, 2]) == [-3, -1, 0, 2, 5]
    assert merge_sort(["b", "a", "c"]) == ["a", "b", "c"]

    # The input list is not modified.
    original = [4, 2, 3, 1]
    assert merge_sort(original) == [1, 2, 3, 4]
    assert original == [4, 2, 3, 1]

    print("All tests passed.")
    print(merge_sort([5, 2, 9, 1, 7]))
