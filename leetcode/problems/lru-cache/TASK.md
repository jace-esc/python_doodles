# LRU Cache

**Companies:** Amazon, Microsoft, Google, Bloomberg
**Pattern:** Design (Hash Map + Doubly Linked List)
**Difficulty:** Medium

## Problem

Design a Least Recently Used (LRU) cache with a fixed `capacity`. It should
support two operations, both in **O(1)** average time:

- `get(key)`: return the value if `key` exists, otherwise `-1`. Accessing a
  key counts as "using" it.
- `put(key, value)`: insert or update the value for `key`. If inserting a
  new key would exceed `capacity`, evict the **least recently used** key
  first.

Both `get` and `put` count as a "use" of that key for recency purposes.

## Signature

```python
class LRUCache:
    def __init__(self, capacity: int) -> None:
        ...

    def get(self, key: int) -> int:
        ...

    def put(self, key: int, value: int) -> None:
        ...
```

## Example

```
cache = LRUCache(2)
cache.put(1, 1)          # cache: {1=1}
cache.put(2, 2)          # cache: {1=1, 2=2}
cache.get(1)              # returns 1, 1 is now most recently used
cache.put(3, 3)           # evicts key 2 (least recently used), cache: {1=1, 3=3}
cache.get(2)               # returns -1 (not found)
cache.put(4, 4)           # evicts key 1, cache: {3=3, 4=4}
cache.get(1)               # returns -1 (not found)
cache.get(3)               # returns 3
cache.get(4)               # returns 4
```

## Constraints

- `1 <= capacity <= 3000`
- `0 <= key, value <= 10^4`
- At most `2 * 10^5` calls total to `get` and `put`.

<details>
<summary>Hint 1</summary>

A plain dict gives you O(1) key lookup, but dicts don't (by themselves) give
you O(1) "move this to the front" / "evict the oldest" without extra
bookkeeping. Python's `dict` *is* insertion-ordered, though...
</details>

<details>
<summary>Hint 2</summary>

`collections.OrderedDict` supports `move_to_end` and popping the first item,
both O(1) — that alone can solve this cleanly. The classic "from scratch"
approach is a hash map of key -> node plus a doubly linked list to track
recency order, so you can splice any node out in O(1).
</details>

<details>
<summary>Hint 3</summary>

On both `get` and `put` for an existing key, mark that key as most recently
used. On `put` for a *new* key that would exceed capacity, evict from the
least-recently-used end before inserting.
</details>
