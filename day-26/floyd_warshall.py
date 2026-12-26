"""Day 26: Floyd-Warshall All-Pairs Shortest Paths.

Dijkstra (Day 22) and Bellman-Ford (Day 25) start from one source;
Floyd-Warshall finds the shortest path between every pair of nodes by
trying each node as an intermediate stop. Handles negative edges (but
not negative cycles). Runs in O(V^3).
"""

INF = float("inf")


def floyd_warshall(nodes, edges):
    """edges: iterable of (u, v, weight), directed.

    Returns dist, a dict of dicts: dist[u][v] is the shortest distance
    from u to v, or INF when v is unreachable from u.
    """
    dist = {u: {v: (0 if u == v else INF) for v in nodes} for u in nodes}
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w

    for k in nodes:
        for i in nodes:
            if dist[i][k] == INF:
                continue
            for j in nodes:
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist


if __name__ == "__main__":
    nodes = ["A", "B", "C", "D"]
    edges = [
        ("A", "B", 3),
        ("A", "C", 8),
        ("B", "C", 2),
        ("B", "D", 5),
        ("C", "D", 1),
        ("D", "A", 7),
    ]
    dist = floyd_warshall(nodes, edges)
    print("A -> D:", dist["A"]["D"], "| D -> C:", dist["D"]["C"])
    assert dist["A"] == {"A": 0, "B": 3, "C": 5, "D": 6}
    assert dist["B"]["D"] == 3  # B -> C -> D beats direct 5
    assert dist["D"] == {"A": 7, "B": 10, "C": 12, "D": 0}

    # Negative edge without a negative cycle.
    dist2 = floyd_warshall([1, 2, 3], [(1, 2, 4), (1, 3, 5), (2, 3, -2)])
    assert dist2[1][3] == 2

    # Unreachable pair stays at infinity.
    dist3 = floyd_warshall([1, 2], [(1, 2, 1)])
    assert dist3[2][1] == INF

    print("All tests passed")
