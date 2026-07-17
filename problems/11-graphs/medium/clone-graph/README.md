# Clone Graph

| | |
|---|---|
| **LeetCode ID** | 133 |
| **Difficulty** | Medium |
| **Category** | Graphs |
| **Pattern** | DFS/BFS, Cloning |
| **LeetCode URL** | https://leetcode.com/problems/clone-graph/ |

## Problem

Given a reference of a node in a connected undirected graph, return a deep copy (clone) of the graph. Each node in the graph contains a value (int) and a list (List[Node]) of its neighbors.

## Examples

**Example 1:**
```
Input: adjList = [[2,4],[1,3],[2,4],[1,3]]
Output: [[2,4],[1,3],[2,4],[1,3]]
```

**Example 2:**
```
Input: adjList = [[]]
Output: [[]]
```

**Example 3:**
```
Input: adjList = []
Output: []
```

## Constraints

- The number of nodes in the graph is in the range [0, 100].
- 1 <= Node.val <= 100
- Node.val is unique for each node.
- There are no repeated edges and no self-loops in the graph.
- The Graph is connected and all nodes can be visited starting from the given node.

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(V + E)

**Space Complexity:** O(V)

**Key Idea:** DFS/BFS with a hash map from original node to its clone; create neighbors lazily and recurse on unvisited neighbors.
