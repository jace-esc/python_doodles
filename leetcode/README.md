# LeetCode Practice

Each folder in `problems/` is one problem:

```
problems/<slug>/
  TASK.md              problem statement, examples, constraints, hints (collapsed)
  solution.py           your work — fill in the function/class body
  test_solution.py       pytest tests (examples + edge cases)
  reference/solution.py   a correct solution, used to sanity-check the tests
```

## Workflow

1. Open `problems/<slug>/TASK.md`, read the problem. Expand hints only if stuck.
2. Implement in `problems/<slug>/solution.py`.
3. Run the tests for that problem:

```bash
uv run pytest leetcode/problems/<slug> -v
```

Run everything at once:

```bash
uv run pytest leetcode/problems -v
```

Track status in [progress.md](progress.md) as you go.
