# Top K Frequent Elements

**Companies:** Amazon, Meta, Google
**Pattern:** Hash Map + Heap (or bucket sort)
**Difficulty:** Medium

## Problem

Given an integer array `nums` and an integer `k`, return the `k` most
frequent elements. Order of the result doesn't matter.

## Signature

```python
def top_k_frequent(nums: list[int], k: int) -> list[int]:
    ...
```

## Examples

```
Input: nums = [1,1,1,2,2,3], k = 2
Output: [1, 2]   (any order)
Explanation: 1 appears 3 times, 2 appears 2 times, 3 appears once

Input: nums = [1], k = 1
Output: [1]
```

## Constraints

- `1 <= len(nums) <= 10^5`
- `-10^4 <= nums[i] <= 10^4`
- `k` is between `1` and the number of distinct elements in `nums`.
- The answer is guaranteed to be unique for the test cases used here (no
  ties sitting exactly on the cutoff frequency), so you don't need to worry
  about tie-breaking rules.

<details>
<summary>Hint 1</summary>

First step is easy: count frequencies with a hash map. The interesting part
is picking the top `k` efficiently — sorting all unique values by frequency
is O(n log n). Can you do better?
</details>

<details>
<summary>Hint 2</summary>

A heap of size `k` gets you O(n log k). Even faster: bucket sort — since
frequency can't exceed `len(nums)`, make a list of buckets indexed by
frequency and place each value in `buckets[frequency]`, then read off the
top buckets from the high end.
</details>

<details>
<summary>Hint 3</summary>

`collections.Counter` and `heapq.nlargest` will get you a working solution
fast if you want to focus on the bucket-sort approach as a follow-up
optimization.
</details>
