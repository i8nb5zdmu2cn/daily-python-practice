# Day 25: Bellman-Ford Shortest Paths

Relaxes every edge V-1 times, so unlike Dijkstra (Day 22) it handles
negative edge weights. One extra pass detects a reachable negative
cycle and raises `ValueError` instead of returning wrong distances.
Unreachable nodes keep distance infinity. Runs in O(V * E).

Run: `python3 day-25/bellman_ford.py`
