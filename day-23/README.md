# Day 23: Topological Sort

Orders the nodes of a directed acyclic graph so every edge `u -> v`
places `u` before `v`, using Kahn's algorithm: repeatedly remove a
node with indegree zero. Returns `None` when the graph has a cycle.
Runs in O(V + E). Follows the graph sequence of Day 18 (BFS),
Day 19 (DFS) and Day 22 (Dijkstra).

Run: `python3 day-23/topological_sort.py`
