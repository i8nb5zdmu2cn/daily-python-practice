# Day 15：前缀和

练习前缀和：预处理一次，之后任意区间求和都是 O(1)。

- `build_prefix(nums)`：构造前缀数组，`prefix[i]` 是前 i 个数之和（带前导 0）。
- `range_sum(prefix, left, right)`：用 `prefix[right + 1] - prefix[left]` 求闭区间 `[left, right]` 的和。

运行：

```bash
python3 day-15/prefix_sum.py
```
