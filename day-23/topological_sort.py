"""Day 23: Topological sort (Kahn's algorithm).

Orders the nodes of a directed acyclic graph so every edge u -> v
places u before v. Repeatedly removes a node with indegree zero.
Returns None when the graph contains a cycle. Runs in O(V + E).
"""

from collections import deque


def topological_sort(graph):
    indegree = {node: 0 for node in graph}
    for node, neighbours in graph.items():
        for neighbour in neighbours:
            indegree.setdefault(neighbour, 0)
            indegree[neighbour] += 1

    ready = deque(sorted(n for n, d in indegree.items() if d == 0))
    order = []
    while ready:
        node = ready.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            indegree[neighbour] -= 1
            if indegree[neighbour] == 0:
                ready.append(neighbour)

    return order if len(order) == len(indegree) else None


if __name__ == "__main__":
    courses = {
        "math": ["physics", "cs"],
        "physics": ["engineering"],
        "cs": ["engineering"],
        "english": [],
        "engineering": [],
    }
    result = topological_sort(courses)
    print(result)
    assert result is not None
    position = {node: i for i, node in enumerate(result)}
    for node, neighbours in courses.items():
        for neighbour in neighbours:
            assert position[node] < position[neighbour]
    assert topological_sort({"a": ["b"], "b": ["a"]}) is None
    assert topological_sort({}) == []
    print("All tests passed")
