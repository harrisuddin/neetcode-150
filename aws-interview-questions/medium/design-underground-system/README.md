# Design Underground System

| | |
|---|---|
| **LeetCode ID** | 1396 |
| **Difficulty** | Medium |
| **Category** | AWS Interview Questions |
| **Pattern** | Hash Map, Design |
| **AWS Relevance** | Check-in/check-out tracking, transit analytics, telemetry aggregation |

## Problem

An underground railway system is maintaining its customer data. Implement the
`UndergroundSystem` class:

- `UndergroundSystem()` initializes the object.
- `void checkIn(int id, string stationName, int t)` registers a customer's
  check-in at time `t` at station `stationName`.
- `void checkOut(int id, string stationName, int t)` registers a customer's
  check-out at time `t` from station `stationName`.
- `double getAverageTime(string startStation, string endStation)` returns the
  average time to travel between `startStation` and `endStation`. The average
  is computed over all prior travel times from `startStation` to
  `endStation`.

## Examples

**Example 1:**
```
Input:
["UndergroundSystem","checkIn","checkIn","checkIn","checkOut","checkOut",
 "checkOut","getAverageTime","getAverageTime","checkIn","getAverageTime",
 "checkOut","getAverageTime"]
[[],[45,"Leyton",3],[32,"Paradise",8],[27,"Leyton",10],[45,"Waterloo",15],
 [27,"Waterloo",20],[32,"Cambridge",22],["Paradise","Cambridge"],
 ["Leyton","Waterloo"],[10,"Leyton",24],["Leyton","Waterloo"],
 [10,"Waterloo",38],["Leyton","Waterloo"]]
Output: [null,null,null,null,null,null,null,14.0,11.0,null,11.0,null,12.0]
```

## Constraints

- At most 2 * 10^4 calls will be made
- 1 <= id, t <= 10^6
- 1 <= stationName.length <= 10
- All strings consist of uppercase and lowercase English letters
- There will be at least one previous call for any getAverageTime call

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(1) for all operations
**Space Complexity:** O(C + J)
**Key Idea:** Track active check-ins in a dict keyed by customer id. On
check-out, accumulate total time and trip count for the journey key
`(startStation, endStation)`. Average is total / count.
