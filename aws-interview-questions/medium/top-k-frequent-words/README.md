# Top K Frequent Words

| | |
|---|---|
| **LeetCode ID** | 692 |
| **Difficulty** | Medium |
| **Category** | AWS Interview Questions |
| **Pattern** | Heap, Hash Map |
| **AWS Relevance** | Search ranking, trending products, CloudWatch top-N metrics |

## Problem

Given an array of strings `words` and an integer `k`, return the `k` most
frequent strings. Return the answer sorted by the frequency from highest to
lowest. Sort the words with the same frequency by their lexicographical order.

## Examples

**Example 1:**
```
Input: words = ["i","love","leetcode","i","love","coding"], k = 2
Output: ["i","love"]
```

**Example 2:**
```
Input: words = ["the","day","is","sunny","the","the","the","sunny","is","is"], k = 4
Output: ["the","is","sunny","day"]
```

## Constraints

- 1 <= words.length <= 500
- 1 <= words[i].length <= 10
- words[i] consists of lowercase English letters
- k is in the range [1, the number of unique words]

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(N log K)
**Space Complexity:** O(N)
**Key Idea:** Count word frequencies with a Counter, then push all
`(-frequency, word)` pairs into a min-heap. Popping k times yields the top-k
words sorted by frequency descending, with lexicographic ascending for ties.
