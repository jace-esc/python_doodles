# Two Sum

**Companies:** Amazon, Google, Meta, Microsoft, Apple
**Pattern:** Array / Hash Map
**Difficulty:** Easy

## Problem

You're given a list of integers `nums` and an integer `target`. Return the
indices of the two numbers that add up to `target`.

You may assume each input has **exactly one** valid answer, and you may not
use the same element twice. Return the indices in any order.

## Signature

```python
def two_sum(nums: list[int], target: int) -> list[int]:
    ...
```

## Examples

```
Input: nums = [2, 7, 11, 15], target = 9
Output: [0, 1]
Explanation: nums[0] + nums[1] == 9

Input: nums = [3, 2, 4], target = 6
Output: [1, 2]

Input: nums = [3, 3], target = 6
Output: [0, 1]
```

## Constraints

- `2 <= len(nums) <= 10^4`
- `-10^9 <= nums[i] <= 10^9`
- `-10^9 <= target <= 10^9`
- Exactly one valid answer exists.

<details>
<summary>Hint 1</summary>

Brute force is O(n^2) — check every pair. Can you do it in one pass?
</details>

<details>
<summary>Hint 2</summary>

For each number, you know what value you'd need to see *earlier* to complete
the pair (`target - num`). What data structure gives O(1) lookup for "have I
seen this value before, and at what index?"
</details>

<details>
<summary>Hint 3</summary>

Build a hash map of `value -> index` as you iterate once. Before inserting
the current number, check whether its complement is already in the map.
</details>
