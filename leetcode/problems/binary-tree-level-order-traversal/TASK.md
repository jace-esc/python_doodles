# Binary Tree Level Order Traversal

**Companies:** Amazon, Microsoft, Meta
**Pattern:** BFS on a tree
**Difficulty:** Medium

## Problem

Given the root of a binary tree, return its level order traversal — the
node values grouped level by level, left to right, top to bottom.

## Signature

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def level_order(root: TreeNode | None) -> list[list[int]]:
    ...
```

## Examples

```
Input tree:
        3
       / \
      9  20
         / \
        15  7

Output: [[3], [9, 20], [15, 7]]

Input tree: (single node)
    1

Output: [[1]]

Input tree: (empty)
    None

Output: []
```

## Constraints

- The number of nodes is in the range `[0, 2000]`.
- `-1000 <= Node.val <= 1000`.

<details>
<summary>Hint 1</summary>

You need to process nodes level by level, not just "in some traversal
order" — that's the signature of breadth-first search.
</details>

<details>
<summary>Hint 2</summary>

Use a queue. The trick to keeping levels separate: before processing the
next batch, record how many nodes are currently in the queue — that's
exactly the size of the current level.
</details>

<details>
<summary>Hint 3</summary>

For each level, pop exactly `level_size` nodes, collect their values, and
push their children for the next round.
</details>
