# Design Log Storage System

| | |
|---|---|
| **LeetCode ID** | 635 |
| **Difficulty** | Medium |
| **Category** | AWS Interview Questions |
| **Pattern** | Design, Hash Map |
| **AWS Relevance** | CloudWatch Logs indexing, time-range log retrieval |

## Problem

You are given several logs, each log has a unique id and timestamp (timestamp
is a string of the form `Year:Month:Day:Hour:Minute:Second`, for example
`2017:01:01:23:59:59`).

Implement the `LogSystem` class:
- `LogSystem()` initializes the object.
- `void put(int id, string timestamp)` stores the given log with the given
  timestamp.
- `List[int] retrieve(string start, string end, string granularity)` returns
  the ids of logs whose timestamps are within the range `[start, end]`
  inclusive, at the given granularity (`Year`, `Month`, `Day`, `Hour`,
  `Minute`, or `Second`).

## Examples

**Example 1:**
```
Input:
["LogSystem", "put", "put", "put", "retrieve", "retrieve"]
[[], [1, "2017:01:01:23:59:59"], [2, "2017:01:02:23:59:59"],
 [3, "2018:01:01:23:59:59"],
 ["2016:01:01:01:01:01", "2017:12:31:23:59:59", "Year"],
 ["2016:01:01:01:01:01", "2017:01:01:23:59:59", "Hour"]]
Output: [null, null, null, null, [1, 2], [1]]
```

## Constraints

- There will be at most 300 operations.
- The length of timestamp is exactly 19 characters.
- Granularity is one of "Year", "Month", "Day", "Hour", "Minute", "Second".

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(N) for retrieve, O(1) for put
**Space Complexity:** O(N)
**Key Idea:** Split each timestamp into components and store them. On retrieve,
compare only the prefix of components up to the requested granularity using
lexicographic string comparison.
