"""Day 28: Trie (prefix tree).

Stores words character by character so that insert, exact search and
prefix search each cost O(length of the word), independent of how many
words are stored. Shared prefixes share nodes.
"""


class _Node:
    __slots__ = ("children", "is_end")

    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self._root = _Node()

    def insert(self, word: str) -> None:
        node = self._root
        for ch in word:
            node = node.children.setdefault(ch, _Node())
        node.is_end = True

    def _walk(self, prefix: str):
        node = self._root
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None

    def words_with_prefix(self, prefix: str) -> list:
        node = self._walk(prefix)
        if node is None:
            return []
        results = []

        def collect(n, path):
            if n.is_end:
                results.append(path)
            for ch in sorted(n.children):
                collect(n.children[ch], path + ch)

        collect(node, prefix)
        return results


if __name__ == "__main__":
    trie = Trie()
    for word in ("apple", "app", "application", "banana"):
        trie.insert(word)
    assert trie.search("app")
    assert trie.search("apple")
    assert not trie.search("appl")       # prefix, but not a stored word
    assert not trie.search("orange")
    assert trie.starts_with("appl")
    assert not trie.starts_with("bananas")
    assert trie.words_with_prefix("app") == ["app", "apple", "application"]
    assert trie.words_with_prefix("z") == []
    print("All tests passed")
