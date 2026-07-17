# Logger Rate Limiter

| | |
|---|---|
| **LeetCode ID** | 359 |
| **Difficulty** | Easy |
| **Category** | AWS Interview Questions |
| **Pattern** | Hash Map |
| **AWS Relevance** | Dedup logging in Lambda, CloudWatch log throttling |

## Problem

Design a logger system that receives a stream of messages along with their
timestamps. Each unique message should only be printed at most every 10
seconds (i.e., a message printed at timestamp t will prevent other identical
messages from being printed until timestamp t + 10).

All messages will come in chronological order (timestamp is monotonically
increasing). Several messages may arrive at the same timestamp.

Implement the `Logger` class:
- `Logger()` initializes the logger object.
- `bool shouldPrintMessage(int timestamp, string message)` returns true if the
  message should be printed in the given timestamp, otherwise returns false.

## Examples

**Example 1:**
```
Input:
["Logger", "shouldPrintMessage", "shouldPrintMessage", "shouldPrintMessage", "shouldPrintMessage", "shouldPrintMessage", "shouldPrintMessage"]
[[], [1, "foo"], [2, "bar"], [3, "foo"], [8, "bar"], [10, "foo"], [11, "foo"]]
Output: [null, true, true, false, false, false, true]
```

## Constraints

- 0 <= timestamp <= 10^9
- 1 <= message.length <= 30
- At most 10^4 calls will be made to shouldPrintMessage
- Each message is a lowercase/uppercase English letter

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(1) per call
**Space Complexity:** O(M) where M is the number of unique messages
**Key Idea:** Use a hash map mapping each message to its last printed timestamp.
On each call, check if 10+ seconds have elapsed; if so, update and return true.
