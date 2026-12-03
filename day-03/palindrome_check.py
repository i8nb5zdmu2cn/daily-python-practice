"""Day 3: 回文判断 (palindrome check)

判断一个字符串或整数是否为回文：正读反读都一样。
字符串先规范化：只保留字母和数字，并统一转小写，
这样 "A man, a plan, a canal: Panama" 也是回文。
整数用字符串形式比较，负数因为带 '-' 号所以不是回文。
"""


def is_palindrome_str(text: str) -> bool:
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def is_palindrome_number(n: int) -> bool:
    if n < 0:
        return False
    s = str(n)
    return s == s[::-1]


if __name__ == "__main__":
    assert is_palindrome_str("racecar") is True
    assert is_palindrome_str("RaceCar") is True
    assert is_palindrome_str("A man, a plan, a canal: Panama") is True
    assert is_palindrome_str("hello") is False
    assert is_palindrome_str("") is True
    assert is_palindrome_str("a") is True
    assert is_palindrome_str("No 'x' in Nixon") is True
    assert is_palindrome_str("ab") is False
    assert is_palindrome_number(121) is True
    assert is_palindrome_number(123) is False
    assert is_palindrome_number(-121) is False
    assert is_palindrome_number(0) is True

    print("All tests passed.")
    print("racecar:", is_palindrome_str("racecar"))
    print("hello:", is_palindrome_str("hello"))
    print("121:", is_palindrome_number(121))
