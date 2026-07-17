"""
Design Log Storage System (LeetCode 635)

You are given several logs, each log has a unique id and timestamp (timestamp
is a string of the form "Year:Month:Day:Hour:Minute:Second", for example
"2017:01:01:23:59:59").

Implement the LogSystem class:
- LogSystem() initializes the object.
- void put(int id, string timestamp) stores the given log with the given
  timestamp.
- List[int> retrieve(string start, string end, string granularity) returns
  the ids of logs whose timestamps are within the range [start, end] inclusive,
  at the given granularity (Year, Month, Day, Hour, Minute, or Second).

Time Complexity: O(N) for retrieve where N is the number of stored logs
Space Complexity: O(N)
"""

from typing import List


class LogSystem:
    _GRANULARITY_INDEX = {
        "Year": 1,
        "Month": 2,
        "Day": 3,
        "Hour": 4,
        "Minute": 5,
        "Second": 6,
    }

    def __init__(self):
        self._logs = []  # list of (id, timestamp_parts)

    def put(self, id: int, timestamp: str) -> None:
        parts = timestamp.split(":")
        self._logs.append((id, parts))

    def retrieve(self, start: str, end: str, granularity: str) -> List[int]:
        idx = self._GRANULARITY_INDEX[granularity]
        start_parts = start.split(":")[:idx]
        end_parts = end.split(":")[:idx]
        result = []
        for log_id, ts_parts in self._logs:
            ts_slice = ts_parts[:idx]
            if start_parts <= ts_slice <= end_parts:
                result.append(log_id)
        return result
