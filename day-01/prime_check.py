"""Day 1: 素数判断 (prime check)

判断一个整数是否为素数：大于 1，且除了 1 和自身外没有其他约数。
只试除到 sqrt(n) 即可，因为若 n 有大于 sqrt(n) 的约数，
则必有小于 sqrt(n) 的对应约数。
"""


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def primes_up_to(limit: int) -> list[int]:
    return [n for n in range(2, limit + 1) if is_prime(n)]


if __name__ == "__main__":
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False
    assert is_prime(17) is True
    assert is_prime(25) is False
    assert is_prime(97) is True
    assert is_prime(1) is False
    assert is_prime(0) is False
    assert is_prime(-7) is False
    assert primes_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]

    print("All tests passed.")
    print("primes up to 30:", primes_up_to(30))
