# Hand of Straights

| | |
|---|---|
| **LeetCode ID** | 846 |
| **Difficulty** | Medium |
| **Category** | Greedy |
| **Pattern** | Greedy, Hash Map |
| **LeetCode URL** | https://leetcode.com/problems/hand-of-straights/ |

## Problem

Alice has a hand of cards, given as an array of integers. Rearrange the cards into groups so that each group is of size groupSize, and consists of groupSize consecutive cards. Return true if she can, or false otherwise.

## Examples

**Example 1:**
```
Input: hand = [1,2,3,6,2,3,4,7,8], groupSize = 3
Output: true
Explanation: Alice's hand can be rearranged as [1,2,3],[2,3,4],[6,7,8]
```

**Example 2:**
```
Input: hand = [1,2,3,4,5], groupSize = 4
Output: false
Explanation: Alice's hand can not be rearranged into groups of 4.
```

## Constraints

- 1 <= hand.length <= 10^4
- 0 <= hand[i] <= 10^9
- 1 <= groupSize <= hand.length

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n log n)

**Space Complexity:** O(n)

**Key Idea:** Count frequencies with a hash map, then greedily form groups starting from the smallest card each time.
