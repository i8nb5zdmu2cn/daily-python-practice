# Day 7: 队列 (Queue)

## 做法

用 `collections.deque` 实现一个简单的队列：先进先出（FIFO）。

- 像排队买票：先来的人先办完离开，只能从队尾加入、从队首取出，不能插队。
- `enqueue` 把元素加入队尾，`dequeue` 取出并返回队首元素，`peek` 只看队首不取出。
- `is_empty` 判断是否为空；空队列 `dequeue` / `peek` 会报 `IndexError`。
- 和 Day 6 的栈正好相反：栈是后进先出（LIFO），队列是先进先出（FIFO）。用 `deque` 而不用列表，是因为队首取出用 `popleft()` 是 O(1)，列表的 `pop(0)` 是 O(n)。

## 运行

```bash
python3 day-07/queue.py
```

输出应为：

```
All tests passed.
dequeue order: ['a', 'b', 'c']
```

文件内含少量 `assert` 自测，覆盖空队列、入队出队顺序、`peek` 不取出、长度、空队列报错，以及不同类型元素。
