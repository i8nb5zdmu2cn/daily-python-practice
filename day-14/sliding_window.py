"""Day 14: sliding window — longest substring without repeating characters.

Move a window [left, right] across the string, keeping the characters
inside it unique with a set. When a duplicate appears, shrink the window
from the left until it is unique again. Track the longest window seen.
Run: python3 day-14/sliding_window.py
"""


def longest_unique_substring(s):
    """Return the longest substring of s with no repeating characters."""
    seen = set()
    left = 0
    best = ""
    for right, ch in enumerate(s):
        while ch in seen:
            seen.remove(s[left])
            left += 1
        seen.add(ch)
        if right - left + 1 > len(best):
            best = s[left:right + 1]
    return best


def length_of_longest_unique_substring(s):
    """Return the length of the longest substring with no repeats."""
    return len(longest_unique_substring(s))


if __name__ == "__main__":
    assert longest_unique_substring("") == ""
    assert longest_unique_substring("abcabcbb") == "abc"
    assert longest_unique_substring("bbbbb") == "b"
    assert longest_unique_substring("pwwkew") == "wke"
    assert longest_unique_substring("abcdef") == "abcdef"
    assert length_of_longest_unique_substring("abcabcbb") == 3
    assert length_of_longest_unique_substring("pwwkew") == 3
    assert length_of_longest_unique_substring("") == 0
    print("All tests passed.")
    print("longest in 'abcabcbb' =", longest_unique_substring("abcabcbb"))
