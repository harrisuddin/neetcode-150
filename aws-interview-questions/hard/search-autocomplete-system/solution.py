"""
Design Search Autocomplete System (LeetCode 642)

Design a search autocomplete system for a search engine. Users may input
sentences (at most one sentence per character, except the '#' character which
ends the input). Given a list of sentences and their frequencies, implement
the AutocompleteSystem class:

- AutocompleteSystem(sentences, times) initializes the system with the
  sentences and their times.
- List[str] input(c) returns the top 3 historical hot sentences that have the
  same prefix as the part of the sentence already typed. Sort by hot degree
  (descending) then ASCII code order (ascending). If fewer than 3, return as
  many as there are. When input is '#', store the current sentence and reset.

Time Complexity: O(P + M log M) per input where P is matching sentences and
M is the number of matches
Space Complexity: O(S * L) where S is number of sentences and L is avg length
"""

from typing import List


class TrieNode:
    def __init__(self):
        self.children = {}
        self.freq = 0  # frequency of the sentence ending at this node


class AutocompleteSystem:
    def __init__(self, sentences: List[str], times: List[int]):
        self._root = TrieNode()
        self._current_node = self._root
        self._current_input = []

        for sentence, freq in zip(sentences, times):
            self._insert(sentence, freq)

    def _insert(self, sentence: str, freq: int) -> None:
        node = self._root
        for ch in sentence:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.freq += freq

    def _search_prefix(self, prefix: str) -> List[str]:
        node = self._root
        for ch in prefix:
            if ch not in node.children:
                return []
            node = node.children[ch]
        # Collect all sentences under this node
        results = []
        self._dfs(node, prefix, results)
        return results

    def _dfs(self, node: TrieNode, prefix: str, results: list) -> None:
        if node.freq > 0:
            results.append((node.freq, prefix))
        for ch in sorted(node.children.keys()):
            self._dfs(node.children[ch], prefix + ch, results)

    def input(self, c: str) -> List[str]:
        if c == "#":
            # Store the current sentence
            sentence = "".join(self._current_input)
            self._insert(sentence, 1)
            self._current_input = []
            self._current_node = self._root
            return []

        self._current_input.append(c)
        prefix = "".join(self._current_input)
        matches = self._search_prefix(prefix)

        # Sort by frequency descending, then lexicographically ascending
        matches.sort(key=lambda x: (-x[0], x[1]))

        return [s for _, s in matches[:3]]
