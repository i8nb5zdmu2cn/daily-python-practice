"""Day 8: singly linked list.

A minimal singly linked list with append, prepend, find, delete and
conversion to a plain list. Self-test with asserts.
"""


class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        """Add a value at the end."""
        if self.head is None:
            self.head = Node(value)
            return
        node = self.head
        while node.next is not None:
            node = node.next
        node.next = Node(value)

    def prepend(self, value):
        """Add a value at the front."""
        self.head = Node(value, self.head)

    def find(self, value):
        """Return True if value is in the list."""
        node = self.head
        while node is not None:
            if node.value == value:
                return True
            node = node.next
        return False

    def delete(self, value):
        """Delete the first node holding value. Return True if deleted."""
        if self.head is None:
            return False
        if self.head.value == value:
            self.head = self.head.next
            return True
        node = self.head
        while node.next is not None:
            if node.next.value == value:
                node.next = node.next.next
                return True
            node = node.next
        return False

    def to_list(self):
        values = []
        node = self.head
        while node is not None:
            values.append(node.value)
            node = node.next
        return values


if __name__ == "__main__":
    ll = LinkedList()
    assert ll.to_list() == []
    assert ll.find("a") is False
    assert ll.delete("a") is False

    ll.append("b")
    ll.append("c")
    ll.prepend("a")
    assert ll.to_list() == ["a", "b", "c"]
    assert ll.find("b") is True
    assert ll.find("z") is False

    assert ll.delete("b") is True
    assert ll.to_list() == ["a", "c"]
    assert ll.delete("a") is True
    assert ll.to_list() == ["c"]
    assert ll.delete("z") is False
    assert ll.to_list() == ["c"]

    print("All tests passed.")
    print("list:", ll.to_list())
