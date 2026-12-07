"""Day 7: 队列 (Queue)

用 collections.deque 实现一个简单的队列：先进先出（FIFO）。

就像排队买票：先来的人先办完离开，
只能从队尾加入、从队首取出，不能插队。
和 Day 6 的栈正好相反：栈是后进先出，队列是先进先出。
"""

from collections import deque


class Queue:
    """一个简单的队列，只从队尾加入、从队首取出。"""

    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        """把元素加入队尾。"""
        self._items.append(item)

    def dequeue(self):
        """取出并返回队首元素；空队列时报错。"""
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def peek(self):
        """只看队首元素，不取出；空队列时报错。"""
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._items[0]

    def is_empty(self):
        """队列是否为空。"""
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)


if __name__ == "__main__":
    q = Queue()
    assert q.is_empty()
    assert len(q) == 0

    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    assert len(q) == 3
    assert q.peek() == 1
    assert len(q) == 3  # peek 不取出

    assert q.dequeue() == 1
    assert q.dequeue() == 2
    assert q.peek() == 3
    assert q.dequeue() == 3
    assert q.is_empty()

    # 空队列 dequeue / peek 都应报错
    try:
        q.dequeue()
        raise AssertionError("empty dequeue should raise")
    except IndexError:
        pass
    try:
        q.peek()
        raise AssertionError("empty peek should raise")
    except IndexError:
        pass

    # 队列能装不同类型；先入队先出队
    q.enqueue("a")
    q.enqueue("b")
    assert q.dequeue() == "a"
    assert q.dequeue() == "b"
    assert q.is_empty()

    print("All tests passed.")
    demo = Queue()
    for ch in "abc":
        demo.enqueue(ch)
    print("dequeue order:", [demo.dequeue(), demo.dequeue(), demo.dequeue()])
