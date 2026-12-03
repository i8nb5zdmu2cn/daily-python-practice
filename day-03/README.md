# Day 3: 回文判断 (Palindrome Check)

## 做法

回文就是正读反读都一样的序列。

- 字符串：先规范化——只保留字母和数字并统一转小写，再与反转后的结果比较。这样 `"A man, a plan, a canal: Panama"` 和 `"No 'x' in Nixon"` 也算回文。
- 整数：转成字符串后同样与反转比较；负数带 `-` 号，所以不是回文。

用切片 `[::-1]` 得到反转后的字符串，比较一次即可，时间复杂度 O(n)。

## 运行

```bash
python3 day-03/palindrome_check.py
```

输出应为：

```
All tests passed.
racecar: True
hello: False
121: True
```

文件内含少量 `assert` 自测，覆盖大小写、标点空格、空串、单字符、非回文，以及正负整数。
