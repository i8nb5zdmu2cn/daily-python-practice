# Day 27: LRU Cache

A least-recently-used cache built from a hash map (Day 9) plus a doubly
linked list: the map finds entries in O(1), the list keeps them ordered
by recency so evicting the oldest entry is also O(1).

Run: `python3 day-27/lru_cache.py`
