# Day 16：双指针

练习双指针：在已排序数组里找和为目标值的两个数，O(n) 时间、O(1) 额外空间。

- `two_sum_sorted(nums, target)`：左右指针从两端向中间收拢，和太小左指针右移，和太大右指针左移，相等时返回下标对 `(i, j)`，不存在返回 `None`。

运行：

```bash
python3 day-16/two_pointers.py
```
