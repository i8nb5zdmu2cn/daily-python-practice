# Day 31: Prim's Minimum Spanning Tree

Grows one tree from a start node, always adding the cheapest edge
leaving it (binary heap), unlike Day 24's Kruskal which sorts all
edges. Raises `ValueError` on a disconnected graph. O(E log V).

Run: `python3 day-31/prim_mst.py`
