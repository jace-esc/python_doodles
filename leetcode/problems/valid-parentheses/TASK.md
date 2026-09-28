# Valid Parentheses

**Companies:** Amazon, Microsoft, Google, Bloomberg
**Pattern:** Stack
**Difficulty:** Easy

## Problem

Given a string `s` containing just the characters `(`, `)`, `{`, `}`, `[`,
`]`, determine whether the brackets are valid: every opening bracket must be
closed by the same type of bracket, and in the correct order.

## Signature

```python
def is_valid(s: str) -> bool:
    ...
```

## Examples

```
Input: s = "()"
Output: True

Input: s = "()[]{}"
Output: True

Input: s = "(]"
Output: False

Input: s = "([)]"
Output: False
Explanation: brackets close out of order

Input: s = "{[]}"
Output: True
```

## Constraints

- `1 <= len(s) <= 10^4`
- `s` consists only of the characters `()[]{}`.

<details>
<summary>Hint 1</summary>

Think about which bracket needs to close first when you have nested pairs
like `{[]}` — the most recently opened one. What data structure naturally
gives you "most recent first"?
</details>

<details>
<summary>Hint 2</summary>

Push opening brackets onto a stack. When you hit a closing bracket, it must
match whatever is on top of the stack.
</details>

<details>
<summary>Hint 3</summary>

Two failure modes to watch for: a closing bracket that doesn't match the top
of the stack (or the stack is empty), and leftover unclosed brackets after
the string ends.
</details>
