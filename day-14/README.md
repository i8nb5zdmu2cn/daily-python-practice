# Day 14：滑动窗口

练习滑动窗口：找最长无重复字符子串。

- `longest_unique_substring(s)`：左右指针维护一个无重复字符的窗口，遇到重复字符就从左收缩，记录见过最长的窗口。
- `length_of_longest_unique_substring(s)`：返回最长无重复子串的长度。

运行：

```bash
python3 day-14/sliding_window.py
```
