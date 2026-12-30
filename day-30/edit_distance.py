"""Day 30: Edit distance (Levenshtein).

Minimum insertions, deletions or substitutions to turn one string into
another, computed with a DP table where dp[i][j] covers the first i
characters of a and the first j of b. Runs in O(len(a) * len(b)).
"""


def edit_distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        cur = [i] + [0] * len(b)
        for j, cb in enumerate(b, start=1):
            cur[j] = min(
                prev[j] + 1,                    # delete ca
                cur[j - 1] + 1,                 # insert cb
                prev[j - 1] + (ca != cb),       # substitute, or match
            )
        prev = cur
    return prev[len(b)]


if __name__ == "__main__":
    assert edit_distance("", "") == 0
    assert edit_distance("abc", "abc") == 0
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("flaw", "lawn") == 2
    assert edit_distance("", "abc") == 3
    assert edit_distance("abc", "") == 3
    assert edit_distance("abc", "abd") == 1
    print("All tests passed")
