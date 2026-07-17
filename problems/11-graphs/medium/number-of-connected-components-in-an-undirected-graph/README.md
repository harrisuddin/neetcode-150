# Number of Connected Components in an Undirected Graph

| | |
|---|---|
| **LeetCode ID** | 323 |
| **Difficulty** | Medium |
| **Category** | Graphs |
| **Pattern** | Union Find/DFS |
| **LeetCode URL** | https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/ |

## Problem

You have a graph of n nodes. You are given an integer n and an array edges where edges[i] = [ai, bi] indicates that there is an edge between ai and bi in the graph. Return the number of connected components in the graph.

## Examples

**Example 1:**
```
Input: n = 5, edges = [[0,1],[1,2],[3,4]]
Output: 2
```

**Example 2:**
```
Input: n = 5, edges = [[0,1],[1,2],[2,3],[3,4]]
Output: 1
```

## Constraints

- 1 <= n <= 2000
- 1 <= edges.length <= 5000
- edges[i].length == 2
- 0 <= ai <= bi < n
- ai != bi
- There are no repeated edges.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n + E * α(n))

**Space Complexity:** O(n)

**Key Idea:** Union-Find merges components for each edge; the number of distinct roots at the end is the component count.
