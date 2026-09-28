# Merge Intervals

**Companies:** Meta, Google, Amazon, Microsoft
**Pattern:** Sorting / Arrays
**Difficulty:** Medium

## Problem

Given a list of intervals `[start, end]`, merge all overlapping intervals and
return a list of the non-overlapping intervals that cover all the intervals
in the input. Intervals may arrive in any order.

Two intervals overlap (and must be merged) if they touch or share any point,
e.g. `[1, 4]` and `[4, 5]` merge into `[1, 5]`.

## Signature

```python
def merge(intervals: list[list[int]]) -> list[list[int]]:
    ...
```

## Examples

```
Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]
Explanation: [1,3] and [2,6] overlap, merge into [1,6]

Input: intervals = [[1,4],[4,5]]
Output: [[1,5]]
```

## Constraints

- `1 <= len(intervals) <= 10^4`
- `intervals[i].length == 2`
- `0 <= start <= end <= 10^5`

<details>
<summary>Hint 1</summary>

If the intervals were already sorted by start time, could you do this in a
single left-to-right pass?
</details>

<details>
<summary>Hint 2</summary>

Sort by start. Keep a "current merged interval" as you scan; if the next
interval's start is <= the current merged interval's end, extend it,
otherwise close it out and start a new one.
</details>

<details>
<summary>Hint 3</summary>

Watch the boundary case where intervals touch exactly (`[1,4]` and `[4,5]`)
— that still counts as overlapping and should merge.
</details>
