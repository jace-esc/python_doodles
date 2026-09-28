# Longest Substring Without Repeating Characters

**Companies:** Amazon, Meta, Microsoft, Bloomberg
**Pattern:** Sliding Window
**Difficulty:** Medium

## Problem

Given a string `s`, find the length of the longest substring that doesn't
contain any repeated characters.

## Signature

```python
def length_of_longest_substring(s: str) -> int:
    ...
```

## Examples

```
Input: s = "abcabcbb"
Output: 3
Explanation: the answer is "abc", length 3

Input: s = "bbbbb"
Output: 1
Explanation: the answer is "b", length 1

Input: s = "pwwkew"
Output: 3
Explanation: the answer is "wke", length 3
             ("pwke" is a subsequence, not a substring)
```

## Constraints

- `0 <= len(s) <= 5 * 10^4`
- `s` consists of English letters, digits, symbols, and spaces.

<details>
<summary>Hint 1</summary>

Brute force checks every substring, which is O(n^2) or worse. Can you slide
a window across the string and only move its edges when needed?
</details>

<details>
<summary>Hint 2</summary>

Keep a window `[left, right]` that's always duplicate-free, and a hash set
(or hash map of char -> last seen index) of what's currently in it. Grow
`right` one step at a time.
</details>

<details>
<summary>Hint 3</summary>

When you're about to add a character that's already in the window, shrink
from `left` until the duplicate is gone (or, with a map of last-seen index,
jump `left` directly past the previous occurrence). Track the max window
size seen so far.
</details>
