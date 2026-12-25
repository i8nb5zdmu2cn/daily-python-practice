"""Day 25: Bellman-Ford Shortest Paths.

Relaxes every edge V-1 times, so unlike Dijkstra (Day 22) it handles
negative edge weights. One extra pass detects a reachable negative
cycle. Runs in O(V * E).
"""

INF = float("inf")


def bellman_ford(nodes, edges, source):
    """edges: iterable of (u, v, weight), directed.

    Returns (dist, prev). Raises ValueError if a negative cycle is
    reachable from source; unreachable nodes keep distance INF.
    """
    dist = {n: INF for n in nodes}
    prev = {n: None for n in nodes}
    dist[source] = 0

    for _ in range(len(nodes) - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] != INF and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                changed = True
        if not changed:
            break

    for u, v, w in edges:
        if dist[u] != INF and dist[u] + w < dist[v]:
            raise ValueError("negative cycle reachable from source")

    return dist, prev


def reconstruct_path(prev, target):
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = prev[node]
    return path[::-1]


if __name__ == "__main__":
    nodes = ["A", "B", "C", "D", "E"]
    edges = [
        ("A", "B", 6),
        ("A", "D", 7),
        ("B", "C", 5),
        ("B", "D", 8),
        ("B", "E", -4),
        ("C", "B", -2),
        ("D", "C", -3),
        ("D", "E", 9),
        ("E", "A", 2),
        ("E", "C", 7),
    ]
    dist, prev = bellman_ford(nodes, edges, "A")
    print("Distances from A:", dist)
    assert dist == {"A": 0, "B": 2, "C": 4, "D": 7, "E": -2}
    assert reconstruct_path(prev, "E") == ["A", "D", "C", "B", "E"]

    # Unreachable node stays at infinity, no crash.
    dist2, _ = bellman_ford([1, 2, 3], [(1, 2, 1)], 1)
    assert dist2[3] == INF

    # Reachable negative cycle is reported, not silently wrong.
    try:
        bellman_ford(["X", "Y"], [("X", "Y", 1), ("Y", "X", -3)], "X")
        raise AssertionError("expected ValueError")
    except ValueError:
        pass

    print("All tests passed")
