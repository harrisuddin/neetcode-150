# Design Search Autocomplete System

| | |
|---|---|
| **LeetCode ID** | 642 |
| **Difficulty** | Hard |
| **Category** | AWS Interview Questions |
| **Pattern** | Trie, Design |
| **AWS Relevance** | Search autocomplete service, CloudSearch suggestions |

## Problem

Design a search autocomplete system for a search engine. Users may input
sentences (at most one sentence per character, except the `#` character which
ends the input). Given a list of sentences and their frequencies, implement
the `AutocompleteSystem` class:

- `AutocompleteSystem(sentences, times)` initializes the system with the
  sentences and their times.
- `List[str] input(c)` returns the top 3 historical hot sentences that have
  the same prefix as the part of the sentence already typed. Sort by hot
  degree (descending) then ASCII code order (ascending). If fewer than 3,
  return as many as there are. When input is `#`, store the current sentence
  and reset.

## Examples

**Example 1:**
```
Input:
["AutocompleteSystem","input","input","input","input"]
[[["i love you","island","iroman","i love leetcode"],[5,3,2,2]],
 ["i"],[" "],["a"],["#"]]
Output: [null,["i love you","island","i love leetcode"],
         ["i love you","i love leetcode"],[],[]]
```

## Constraints

- n == sentences.length
- n == times.length
- 1 <= n <= 100
- 1 <= sentences[i].length <= 100
- 1 <= times[i] <= 50
- 0 <= input.length <= 1000
- Sentences consist of lowercase English letters and ' ' (space)
- No two consecutive spaces in a sentence

## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** O(P + M log M) per input where P is prefix traversal and M is matches
**Space Complexity:** O(S * L) where S is number of sentences and L is avg length
**Key Idea:** Build a trie where each node stores the frequency of the sentence
ending there. On each input character, traverse the trie to the current prefix
node, DFS to collect all matching sentences, sort by frequency and ASCII order,
and return the top 3.
