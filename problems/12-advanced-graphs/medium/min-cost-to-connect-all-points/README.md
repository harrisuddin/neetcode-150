# Min Cost to Connect All Points

| | |
|---|---|
| **LeetCode ID** | 1584 |
| **Difficulty** | Medium |
| **Category** | Advanced Graphs |
| **Pattern** | MST (Prim's/Kruskal's) |
| **LeetCode URL** | https://leetcode.com/problems/min-cost-to-connect-all-points/ |

## Problem

You are given an array points representing integer coordinates of some points on a 2D plane, where points[i] = [xi, yi]. The cost of connecting two points [xi, yi] and [xj, yj] is the Manhattan distance |xi - xj| + |yi - yj|. Return the minimum cost to make all points connected. All points are connected if there is exactly one simple path between any two points.

## Examples

**Example 1:**
```
Input: points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
Output: 20
```

**Example 2:**
```
Input: points = [[3,12],[-2,5],[-4,1]]
Output: 18
```

## Constraints

- 1 <= points.length <= 1000
- -10^6 <= xi, yi <= 10^6
- All pairs (xi, yi) are distinct.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(n^2)

**Space Complexity:** O(n)

**Key Idea:** Prim's algorithm: grow the MST by repeatedly adding the cheapest edge connecting an in-tree node to an out-of-tree node.
