"""
Design Underground System (LeetCode 1396)

An underground railway system is maintaining its customer data. Implement the
UndergroundSystem class:

- UndergroundSystem() initializes the object.
- void checkIn(int id, string stationName, int t) registers a customer's
  check-in at time t at station stationName.
- void checkOut(int id, string stationName, int t) registers a customer's
  check-out at time t from station stationName.
- double getAverageTime(string startStation, string endStation) returns the
  average time to travel between startStation and endStation. The average is
  computed over all prior travel times from startStation to endStation.

Time Complexity: O(1) for all operations
Space Complexity: O(C + J) where C is active check-ins and J is unique journeys
"""

from collections import defaultdict


class UndergroundSystem:
    def __init__(self):
        self._check_ins = {}  # id -> (stationName, t)
        # (start, end) -> [total_time, count]
        self._journey_times = defaultdict(lambda: [0, 0])

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self._check_ins[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start_station, start_t = self._check_ins.pop(id)
        key = (start_station, stationName)
        self._journey_times[key][0] += t - start_t
        self._journey_times[key][1] += 1

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total, count = self._journey_times[(startStation, endStation)]
        return total / count
