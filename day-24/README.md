# Day 24: Kruskal's Minimum Spanning Tree

Builds a minimum spanning tree by sorting edges by weight and adding
each edge that connects two different components, using union-find
(Day 21, path compression + union by rank) to skip edges that would
form a cycle. Returns a minimum spanning forest for disconnected
graphs. Runs in O(E log E), dominated by the edge sort.

Run: `python3 day-24/kruskal_mst.py`
