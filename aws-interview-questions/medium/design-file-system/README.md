# Design File System

| | |
|---|---|
| **LeetCode ID** | 1166 |
| **Difficulty** | Medium |
| **Category** | AWS Interview Questions |
| **Pattern** | Trie, Hash Map |
| **AWS Relevance** | S3 key-value path storage, hierarchical resource management |

## Problem

You are asked to design a file system that allows you to create new paths and
associate them with different values.

The format of a path is one or more concatenated strings of the form: `/`
followed by one or more lowercase English letters. For example, `/leetcode`
and `/leetcode/problems` are valid paths while an empty string `""` and `/`
are not.

Implement the `FileSystem` class:
- `FileSystem()` initializes the object.
- `bool createPath(string path, int value)` creates a new path and associates
  a value to it if possible and returns true. Returns false if the path
  already exists or its parent path doesn't exist.
- `int get(string path)` returns the value associated with path or -1 if the
  path doesn't exist.

## Examples

**Example 1:**
```
Input:
["FileSystem","createPath","get"]
[[],["/a",1],["/a"]]
Output: [null,true,1]
```

**Example 2:**
```
Input:
["FileSystem","createPath","createPath","get","createPath","get"]
[[],["/leet",1],["/leet/code",2],["/leet/code"],["/c/d",1],["/c"]]
Output: [null,true,true,2,false,-1]
```

## Constraints

- 2 <= path.length <= 100
- 1 <= value <= 10^9
- At most 10^4 calls will be made to createPath and get

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(L) per operation where L is path length
**Space Complexity:** O(P * L) where P is number of stored paths
**Key Idea:** Store paths in a hash map. On create, verify the path doesn't
already exist and that the parent path (everything up to the last `/`) exists.
