"""Prim's minimum spanning tree.

Day 24 used Kruskal (sort all edges, union-find). Prim grows one tree
from a start node, always adding the cheapest edge leaving the tree,
which suits dense graphs with a binary heap. O(E log V).
"""

import heapq


def prim_mst(graph, start):
    """graph: dict node -> list of (neighbour, weight). Returns
    (total_weight, edges) where edges are (u, v, weight)."""
    seen = {start}
    heap = [(w, start, v) for v, w in graph[start]]
    heapq.heapify(heap)
    total, edges = 0, []
    while heap and len(seen) < len(graph):
        w, u, v = heapq.heappop(heap)
        if v in seen:
            continue
        seen.add(v)
        total += w
        edges.append((u, v, w))
        for nxt, w2 in graph[v]:
            if nxt not in seen:
                heapq.heappush(heap, (w2, v, nxt))
    if len(seen) != len(graph):
        raise ValueError("graph is not connected")
    return total, edges


if __name__ == "__main__":
    g = {
        "A": [("B", 1), ("C", 4)],
        "B": [("A", 1), ("C", 2), ("D", 5)],
        "C": [("A", 4), ("B", 2), ("D", 1)],
        "D": [("B", 5), ("C", 1)],
    }
    total, edges = prim_mst(g, "A")
    assert total == 4, total
    assert len(edges) == 3
    assert prim_mst({"X": []}, "X") == (0, [])
    try:
        prim_mst({"A": [], "B": []}, "A")
        raise AssertionError("should have raised")
    except ValueError:
        pass
    print("All tests passed.")
    print(f"MST weight = {total}, edges = {edges}")
