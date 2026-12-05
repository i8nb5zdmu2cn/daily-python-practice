"""Day 6: 栈 (Stack)

用列表实现一个简单的栈：后进先出（LIFO）。

就像叠盘子：最后放上去的盘子最先被拿走，
只能从顶部放入和取出，不能从中间抽。
"""

class Stack:
    """一个简单的栈，只从顶部操作。"""

    def __init__(self):
        self._items = []

    def push(self, item):
        """把元素压入栈顶。"""
        self._items.append(item)

    def pop(self):
        """取出并返回栈顶元素；空栈时报错。"""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        """只看栈顶元素，不取出；空栈时报错。"""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        """栈是否为空。"""
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)


if __name__ == "__main__":
    s = Stack()
    assert s.is_empty()
    assert len(s) == 0

    s.push(1)
    s.push(2)
    s.push(3)
    assert len(s) == 3
    assert s.peek() == 3
    assert len(s) == 3  # peek 不取出

    assert s.pop() == 3
    assert s.pop() == 2
    assert s.peek() == 1
    assert s.pop() == 1
    assert s.is_empty()

    # 空栈 pop / peek 都应报错
    try:
        s.pop()
        raise AssertionError("empty pop should raise")
    except IndexError:
        pass
    try:
        s.peek()
        raise AssertionError("empty peek should raise")
    except IndexError:
        pass

    # 栈能装不同类型：括号匹配是栈的典型用法
    s.push("(")
    s.push("[")
    assert s.pop() == "["
    assert s.pop() == "("
    assert s.is_empty()

    print("All tests passed.")
    demo = Stack()
    for ch in "abc":
        demo.push(ch)
    print("pop order:", [demo.pop(), demo.pop(), demo.pop()])
