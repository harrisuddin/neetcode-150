# Advanced Graphs

Shortest paths (Dijkstra, Bellman-Ford), MSTs (Prim, Kruskal), and Eulerian paths.

## Problems

| # | Problem | Difficulty | Pattern |
|---|---------|-----------|---------|
| 1 | [Reconstruct Itinerary](./hard/reconstruct-itinerary/README.md) | Hard | Eulerian Path |
| 2 | [Min Cost to Connect All Points](./medium/min-cost-to-connect-all-points/README.md) | Medium | MST (Prim's/Kruskal's) |
| 3 | [Network Delay Time](./medium/network-delay-time/README.md) | Medium | Dijkstra's Algorithm |
| 4 | [Swim in Rising Water](./hard/swim-in-rising-water/README.md) | Hard | Dijkstra's/Binary Search |
| 5 | [Alien Dictionary](./hard/alien-dictionary/README.md) | Hard | Topological Sort |
| 6 | [Cheapest Flights Within K Stops](./medium/cheapest-flights-within-k-stops/README.md) | Medium | Bellman-Ford/Dijkstra's |

## How to Run Tests

```bash
# Run all tests in this category
pytest problems/12-advanced-graphs/

# Run tests for a specific difficulty
pytest problems/12-advanced-graphs/easy/

# Run tests for a specific problem
pytest problems/12-advanced-graphs/easy/reconstruct-itinerary/
```
