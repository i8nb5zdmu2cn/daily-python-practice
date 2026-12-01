# Day 1: 素数判断 (Prime Check)

## 做法

判断整数 `n` 是否为素数：

- `n < 2` 不是素数；
- `n == 2` 是素数；
- 偶数（除 2 外）不是素数；
- 其余情况只试除奇数到 `sqrt(n)`。只试到平方根就够了：如果 `n` 有大于 `sqrt(n)` 的约数，则必有小于 `sqrt(n)` 的对应约数。

还提供 `primes_up_to(limit)`，列出 `2..limit` 内的所有素数。

## 运行

```bash
python3 day-01/prime_check.py
```

输出应为：

```
All tests passed.
primes up to 30: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```

文件内含少量 `assert` 自测，覆盖 2、3、4、17、25、97、1、0、负数，以及 20 以内的素数列表。
