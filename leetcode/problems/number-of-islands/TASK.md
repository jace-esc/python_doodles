# Number of Islands

**Companies:** Amazon, Google, Meta, Microsoft
**Pattern:** Graph traversal (BFS/DFS on a grid)
**Difficulty:** Medium

## Problem

You're given an `m x n` grid of `'1'` (land) and `'0'` (water). An island is
a group of `'1'`s connected horizontally or vertically (not diagonally).
The grid is surrounded by water on all sides. Return the number of islands.

## Signature

```python
def num_islands(grid: list[list[str]]) -> int:
    ...
```

## Examples

```
Input:
grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"],
]
Output: 1

Input:
grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"],
]
Output: 3
```

## Constraints

- `1 <= m, n <= 300`
- `grid[i][j]` is either `'0'` or `'1'` (strings, not ints).

<details>
<summary>Hint 1</summary>

Scan every cell. Whenever you find unvisited land, that's a *new* island —
now you just need to "consume" the whole island so you don't count it again.
</details>

<details>
<summary>Hint 2</summary>

BFS or DFS from that cell, flood-filling into any connected land
(up/down/left/right), marking each visited cell so it's never counted twice
— either mutate the grid in place (e.g. set visited land to `'0'`) or track
a separate visited set.
</details>

<details>
<summary>Hint 3</summary>

Watch your grid bounds on every neighbor check, and remember diagonal
neighbors don't count as connected.
</details>
