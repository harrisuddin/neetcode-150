"""
Logger Rate Limiter (LeetCode 359)

Design a logger system that receives a stream of messages along with their
timestamps. Each unique message should only be printed at most every 10
seconds (i.e., a message printed at timestamp t will prevent other identical
messages from being printed until timestamp t + 10).

All messages will come in chronological order (timestamp is monotonically
increasing). Several messages may arrive at the same timestamp.

Implement the Logger class:
- Logger() initializes the logger object.
- bool shouldPrintMessage(int timestamp, string message) returns true if the
  message should be printed in the given timestamp, otherwise returns false.

Time Complexity: O(1) per shouldPrintMessage call
Space Complexity: O(M) where M is the number of unique messages
"""

class Logger:
    def __init__(self):
        self._last_printed = {}

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        last_ts = self._last_printed.get(message)
        if last_ts is None or timestamp - last_ts >= 10:
            self._last_printed[message] = timestamp
            return True
        return False
