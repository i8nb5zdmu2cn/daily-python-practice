"""Day 22: Dijkstra 最短路径

带权图（边权非负）上从起点到各点的最短距离。
用最小堆当优先队列：每次取出当前距离最小的未定点，
再用它去松弛邻居。接 Day 18 BFS（无权图）和 Day 20 堆。
O((V + E) log V)。
"""
import heapq


def dijkstra(graph, start):
    """graph: {节点: [(邻居, 边权), ...]}，边权须非负。

    返回 {节点: 最短距离}，不可达节点不出现在结果里；
    start 不在 graph 中时只返回 {start: 0}。
    """
    dist = {start: 0}
    heap = [(0, start)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist.get(u, float("inf")):
            continue  # 堆里的旧记录，已有更短路径
        for v, w in graph.get(u, []):
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return dist


def shortest_path(graph, start, goal):
    """返回 (最短距离, 路径列表)；不可达返回 (None, [])。"""
    dist = {start: 0}
    prev = {}
    heap = [(0, start)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist.get(u, float("inf")):
            continue
        if u == goal:
            break
        for v, w in graph.get(u, []):
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                prev[v] = u
                heapq.heappush(heap, (nd, v))
    if goal not in dist:
        return None, []
    path = [goal]
    while path[-1] != start:
        path.append(prev[path[-1]])
    return dist[goal], path[::-1]


if __name__ == "__main__":
    graph = {
        "A": [("B", 1), ("C", 4)],
        "B": [("C", 2), ("D", 5)],
        "C": [("D", 1)],
        "D": [],
        "E": [],  # 孤立点，不可达
    }
    assert dijkstra(graph, "A") == {"A": 0, "B": 1, "C": 3, "D": 4}
    assert shortest_path(graph, "A", "D") == (4, ["A", "B", "C", "D"])
    assert shortest_path(graph, "A", "E") == (None, [])
    assert shortest_path(graph, "A", "A") == (0, ["A"])
    assert dijkstra({}, "X") == {"X": 0}
    print("A -> D:", shortest_path(graph, "A", "D"))
    print("All tests passed")
