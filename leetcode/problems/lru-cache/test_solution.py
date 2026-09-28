import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "lru_cache_solution", Path(__file__).parent / "solution.py"
)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
LRUCache = _module.LRUCache


def test_leetcode_walkthrough_example():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)  # evicts key 2
    assert cache.get(2) == -1
    cache.put(4, 4)  # evicts key 1
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4


def test_missing_key_returns_negative_one():
    cache = LRUCache(2)
    assert cache.get(1) == -1


def test_capacity_one_always_evicts_previous():
    cache = LRUCache(1)
    cache.put(1, 10)
    assert cache.get(1) == 10
    cache.put(2, 20)
    assert cache.get(1) == -1
    assert cache.get(2) == 20


def test_updating_existing_key_refreshes_recency():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(1, 100)  # updates value and marks 1 as most recently used
    cache.put(3, 3)  # should evict 2, not 1
    assert cache.get(1) == 100
    assert cache.get(2) == -1
    assert cache.get(3) == 3


def test_get_marks_key_as_recently_used():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.get(1)  # 1 is now most recently used, 2 is least
    cache.put(3, 3)  # should evict 2
    assert cache.get(2) == -1
    assert cache.get(1) == 1
    assert cache.get(3) == 3
