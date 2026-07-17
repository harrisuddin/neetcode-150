# String Compression

| | |
|---|---|
| **LeetCode ID** | 443 |
| **Difficulty** | Medium |
| **Category** | AWS Interview Questions |
| **Pattern** | Two Pointers |
| **AWS Relevance** | S3 compression, data transfer optimization, log encoding |

## Problem

Given an array of characters `chars`, compress it using the following
algorithm:

Begin with an empty string `s`. For each group of consecutive repeating
characters in `chars`:
- If the group's length is 1, append the character to `s`.
- Otherwise, append the character followed by the group's length.

The compressed string `s` should not be returned separately; instead, modify
the input array `chars` in-place. After you are done modifying the input
array, return the new length of the array.

You must write an algorithm that uses only constant extra space.

## Examples

**Example 1:**
```
Input: chars = ["a","a","b","b","c","c","c"]
Output: Return 6, and the first 6 characters of the input array should be:
["a","2","b","2","c","3"]
```

**Example 2:**
```
Input: chars = ["a","b","b","b","b","b","b","b","b","b","b","b","b"]
Output: Return 4, and the first 4 characters should be: ["a","b","1","2"]
```

## Constraints

- 1 <= chars.length <= 2000
- chars[i] is a lowercase English letter, uppercase English letter, digit, or symbol

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(N)
**Space Complexity:** O(1)
**Key Idea:** Use two pointers — a read pointer to scan consecutive groups and
a write pointer to place the character and its count digits in-place.
