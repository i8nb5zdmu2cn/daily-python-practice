# Day 26: Floyd-Warshall All-Pairs Shortest Paths

Dijkstra (Day 22) and Bellman-Ford (Day 25) start from one source;
Floyd-Warshall finds the shortest path between every pair of nodes by
trying each node as an intermediate stop. Handles negative edges (but
not negative cycles); unreachable pairs stay at infinity.
Runs in O(V^3).

Run: `python3 day-26/floyd_warshall.py`
