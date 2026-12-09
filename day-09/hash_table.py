"""Day 9: hash table.

A minimal hash table with separate chaining: put, get, delete and
membership test. Keys are hashed with Python's built-in hash and
reduced modulo the bucket count. Self-test with asserts.
"""


class HashTable:
    def __init__(self, size=8):
        self.size = size
        self.buckets = [[] for _ in range(size)]

    def _bucket(self, key):
        return hash(key) % self.size

    def put(self, key, value):
        """Insert or overwrite the value for key."""
        bucket = self.buckets[self._bucket(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])

    def get(self, key, default=None):
        """Return the value for key, or default if missing."""
        for pair in self.buckets[self._bucket(key)]:
            if pair[0] == key:
                return pair[1]
        return default

    def delete(self, key):
        """Remove key. Return True if it was present."""
        bucket = self.buckets[self._bucket(key)]
        for pair in bucket:
            if pair[0] == key:
                bucket.remove(pair)
                return True
        return False

    def __contains__(self, key):
        return any(
            pair[0] == key for pair in self.buckets[self._bucket(key)]
        )


if __name__ == "__main__":
    table = HashTable(size=4)
    assert table.get("a") is None
    assert "a" not in table
    assert table.delete("a") is False

    table.put("a", 1)
    table.put("b", 2)
    table.put("c", 3)
    assert table.get("a") == 1
    assert table.get("b") == 2
    assert "a" in table
    assert "z" not in table

    # Overwrite an existing key.
    table.put("a", 10)
    assert table.get("a") == 10

    # Missing keys fall back to the default.
    assert table.get("missing", "n/a") == "n/a"

    assert table.delete("b") is True
    assert table.get("b") is None
    assert "b" not in table
    assert table.delete("b") is False

    # Colliding keys still work: force several keys into few buckets.
    small = HashTable(size=1)
    for key in ("x", "y", "z"):
        small.put(key, key.upper())
    assert small.get("x") == "X"
    assert small.get("y") == "Y"
    assert small.delete("y") is True
    assert small.get("z") == "Z"

    print("All tests passed.")
    print("a =", table.get("a"), ", c =", table.get("c"))
