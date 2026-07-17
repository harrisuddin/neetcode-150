# AWS Interview Questions — LeetCode Style

A curated set of LeetCode problems frequently asked in Amazon/AWS software
development engineer interviews. Amazon is known for emphasizing problem
solving, data structures, and algorithms that map to real-world systems
challenges: caching, rate limiting, log processing, distributed systems
coordination, and efficient data retrieval.

## Why These Problems?

Amazon interviewers tend to favor problems that:
- Have **practical systems applications** (LRU cache, rate limiter, log merge)
- Test **edge case handling** (empty inputs, boundary conditions)
- Require **efficient data structures** (heaps, hash maps, tries)
- Involve **string parsing and processing** (log files, IP addresses, URLs)
- Have **clear optimization paths** (brute force → optimal)

## Problems

| # | Problem | Difficulty | Pattern | AWS Relevance |
|---|---------|-----------|---------|---------------|
| 1 | [LRU Cache](./medium/lru-cache/) | Medium | Design, Hash Map | Caching layer for S3/CloudFront |
| 2 | [Design Log Storage System](./medium/log-storage-system/) | Medium | Design, Hash Map | CloudWatch Logs indexing |
| 3 | [Top K Frequent Words](./medium/top-k-frequent-words/) | Medium | Heap, Hash Map | Search ranking, trending products |
| 4 | [Design Rate Limiter](./medium/design-rate-limiter/) | Medium | Design, Sliding Window | API Gateway throttling |
| 5 | [Merge k Sorted Lists](./hard/merge-k-sorted-lists/) | Hard | Divide & Conquer, Heap | Merging sorted log streams |
| 6 | [Design Search Autocomplete System](./hard/search-autocomplete-system/) | Hard | Trie, Design | Search autocomplete service |
| 7 | [Sliding Window Median](./hard/sliding-window-median/) | Hard | Heap, Sliding Window | CloudWatch metric analytics |
| 8 | [Design Hit Counter](./easy/design-hit-counter/) | Easy | Design, Queue | Request counting per time window |
| 9 | [Logger Rate Limiter](./easy/logger-rate-limiter/) | Easy | Hash Map | Dedup logging in Lambda |
| 10 | [Moving Average from Data Stream](./easy/moving-average/) | Easy | Queue, Design | CloudWatch custom metrics |
| 11 | [Design File System](./medium/design-file-system/) | Medium | Trie, Hash Map | S3 key-value path storage |
| 12 | [Time Based Key-Value Store](./medium/time-based-key-value-store/) | Medium | Binary Search, Design | DynamoDB TTL / versioned data |
| 13 | [Design Underground System](./medium/design-underground-system/) | Medium | Hash Map, Design | Check-in/check-out tracking |
| 14 | [String Compression](./medium/string-compression/) | Medium | Two Pointers | S3 compression, data transfer |
| 15 | [Design Circular Queue](./medium/design-circular-queue/) | Medium | Design, Array | Ring buffer for streaming data |

## How to Run Tests

```bash
# Run all AWS interview question tests
pytest aws-interview-questions/

# Run tests for a specific problem
pytest aws-interview-questions/medium/lru-cache/
```

## Attribution

These problems are sourced from LeetCode and are commonly reported in Amazon
interview experiences on Glassdoor, LeetCode Discuss, and Blind. The solution
implementations are original.
