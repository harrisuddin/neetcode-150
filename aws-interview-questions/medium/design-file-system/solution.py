"""
Design File System (LeetCode 1166)

You are asked to design a file system that allows you to create new paths and
associate them with different values.

The format of a path is one or more concatenated strings of the form:
/ followed by one or more lowercase English letters. For example, "/leetcode"
and "/leetcode/problems" are valid paths while an empty string "" and "/" are
not.

Implement the FileSystem class:
- FileSystem() initializes the object.
- bool createPath(string path, int value) creates a new path and associates
  a value to it if possible and returns true. Returns false if the path
  already exists or its parent path doesn't exist.
- int get(string path) returns the value associated with path or -1 if the
  path doesn't exist.

Time Complexity: O(L) per operation where L is the path length
Space Complexity: O(P * L) where P is the number of paths stored
"""

from typing import Dict


class FileSystem:
    def __init__(self):
        self._paths: Dict[str, int] = {}

    def createPath(self, path: str, value: int) -> bool:
        if path in self._paths:
            return False
        parent = path[:path.rfind("/")]
        if parent and parent not in self._paths:
            return False
        self._paths[path] = value
        return True

    def get(self, path: str) -> int:
        return self._paths.get(path, -1)
