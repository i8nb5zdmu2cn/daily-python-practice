"""Day 11: quick sort.

A classic divide-and-conquer sort: pick a pivot, partition the values
into those smaller than the pivot and those greater than or equal to
it, then sort each side recursively. Returns a new sorted list and
leaves the input unchanged. Self-test with asserts.
"""


def quick_sort(values):
    """Return a new list with the values in ascending order."""
    if len(values) <= 1:
        return list(values)
    pivot = values[len(values) // 2]
    smaller = [v for v in values if v < pivot]
    equal = [v for v in values if v == pivot]
    greater = [v for v in values if v > pivot]
    return quick_sort(smaller) + equal + quick_sort(greater)


if __name__ == "__main__":
    assert quick_sort([]) == []
    assert quick_sort([1]) == [1]
    assert quick_sort([3, 1, 2]) == [1, 2, 3]
    assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert quick_sort([1, 2, 3]) == [1, 2, 3]
    assert quick_sort([2, 1, 2, 1]) == [1, 1, 2, 2]
    assert quick_sort([-3, 0, -1, 5, 2]) == [-3, -1, 0, 2, 5]
    assert quick_sort(["b", "a", "c"]) == ["a", "b", "c"]

    # The input list is not modified.
    original = [4, 2, 3, 1]
    assert quick_sort(original) == [1, 2, 3, 4]
    assert original == [4, 2, 3, 1]

    print("All tests passed.")
    print(quick_sort([5, 2, 9, 1, 7]))
