"""Day 24: Kruskal's Minimum Spanning Tree.

Sorts edges by weight and greedily adds each edge that connects two
different components, using union-find (Day 21) to skip edges that
would form a cycle. Runs in O(E log E).
"""


class UnionFind:
    def __init__(self, nodes):
        self.parent = {n: n for n in nodes}
        self.rank = {n: 0 for n in nodes}

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path halving
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


def kruskal(nodes, edges):
    """edges: iterable of (weight, u, v). Returns (total_weight, mst_edges).

    If the graph is disconnected, returns the minimum spanning forest.
    """
    uf = UnionFind(nodes)
    mst, total = [], 0
    for weight, u, v in sorted(edges):
        if uf.union(u, v):
            mst.append((weight, u, v))
            total += weight
            if len(mst) == len(nodes) - 1:
                break
    return total, mst


if __name__ == "__main__":
    nodes = ["A", "B", "C", "D"]
    edges = [
        (1, "A", "B"),
        (4, "A", "C"),
        (2, "B", "C"),
        (5, "B", "D"),
        (3, "C", "D"),
    ]
    total, mst = kruskal(nodes, edges)
    print("MST:", mst, "total:", total)
    assert total == 6  # A-B (1) + B-C (2) + C-D (3)
    assert len(mst) == 3

    # Disconnected graph -> spanning forest, no crash.
    total2, mst2 = kruskal([1, 2, 3], [(7, 1, 2)])
    assert total2 == 7 and len(mst2) == 1

    # Single node -> empty tree.
    assert kruskal(["X"], []) == (0, [])

    print("All tests passed")
