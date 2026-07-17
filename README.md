# NeetCode 150 — Offline Practice Repository

All 150 NeetCode problems with **problem descriptions**, **worked examples**,
**Python solutions**, and **pytest test harnesses** — designed to work
**fully offline**. Ideal for practicing LeetCode on a plane, train, or
anywhere without internet.

Plus a bonus **AWS Interview Questions** section with 15 problems frequently
asked at Amazon/AWS interviews.

## Quick Start

```bash
# Install pytest (only dependency)
pip install pytest

# Run all 150 + 15 tests
pytest

# Run a specific category
pytest problems/01-arrays-and-hashing/

# Run a specific difficulty within a category
pytest problems/07-trees/easy/

# Run a single problem
pytest problems/01-arrays-and-hashing/easy/contains-duplicate/
```

## Repository Structure

```
neetcode-150/
├── problems/                          # All 150 NeetCode problems
│   ├── 01-arrays-and-hashing/
│   │   ├── README.md                  # Category index
│   │   ├── easy/
│   │   │   ├── contains-duplicate/
│   │   │   │   ├── README.md          # Problem description + examples
│   │   │   │   ├── solution.py        # Python solution
│   │   │   │   └── test_solution.py   # pytest tests
│   │   │   ├── valid-anagram/
│   │   │   └── two-sum/
│   │   └── medium/
│   │       ├── group-anagrams/
│   │       └── ...
│   ├── 02-two-pointers/
│   ├── 03-sliding-window/
│   ├── ...
│   └── 18-bit-manipulation/
├── aws-interview-questions/           # 15 AWS-specific problems
│   ├── README.md
│   ├── easy/
│   ├── medium/
│   └── hard/
├── lib/                               # Shared types (ListNode, TreeNode, Node)
├── generate_repo.py                   # Repo generator script
├── problems_data.py                   # Problem metadata (used by generator)
├── pyproject.toml
└── pytest.ini
```

## Categories

| # | Category | Problems | Difficulty Distribution |
|---|----------|----------|------------------------|
| 01 | [Arrays & Hashing](./problems/01-arrays-and-hashing/) | 9 | 2 Easy, 6 Medium, 1 Hard |
| 02 | [Two Pointers](./problems/02-two-pointers/) | 5 | 1 Easy, 4 Medium |
| 03 | [Sliding Window](./problems/03-sliding-window/) | 6 | 2 Easy, 3 Medium, 1 Hard |
| 04 | [Stack](./problems/04-stack/) | 7 | 2 Easy, 4 Medium, 1 Hard |
| 05 | [Binary Search](./problems/05-binary-search/) | 7 | 2 Easy, 5 Medium |
| 06 | [Linked List](./problems/06-linked-list/) | 11 | 2 Easy, 8 Medium, 1 Hard |
| 07 | [Trees](./problems/07-trees/) | 15 | 3 Easy, 10 Medium, 2 Hard |
| 08 | [Tries](./problems/08-tries/) | 3 | 2 Medium, 1 Hard |
| 09 | [Heap / Priority Queue](./problems/09-heap-priority-queue/) | 7 | 1 Easy, 5 Medium, 1 Hard |
| 10 | [Backtracking](./problems/10-backtracking/) | 9 | 6 Medium, 3 Hard |
| 11 | [Graphs](./problems/11-graphs/) | 13 | 3 Medium, 10 Hard |
| 12 | [Advanced Graphs](./problems/12-advanced-graphs/) | 6 | 6 Hard |
| 13 | [1-D Dynamic Programming](./problems/13-1-d-dynamic-programming/) | 12 | 1 Easy, 8 Medium, 3 Hard |
| 14 | [2-D Dynamic Programming](./problems/14-2-d-dynamic-programming/) | 11 | 8 Medium, 3 Hard |
| 15 | [Greedy](./problems/15-greedy/) | 8 | 2 Easy, 4 Medium, 2 Hard |
| 16 | [Intervals](./problems/16-intervals/) | 6 | 1 Easy, 3 Medium, 1 Hard |
| 17 | [Math & Geometry](./problems/17-math-geometry/) | 8 | 3 Easy, 4 Medium, 1 Hard |
| 18 | [Bit Manipulation](./problems/18-bit-manipulation/) | 7 | 3 Easy, 4 Medium |
| -- | [AWS Interview Questions](./aws-interview-questions/) | 15 | 3 Easy, 8 Medium, 4 Hard |

**Total: 150 NeetCode + 15 AWS = 165 problems**

## How to Use

### For Practice

1. Navigate to a problem directory, e.g. `problems/01-arrays-and-hashing/easy/two-sum/`
2. Read `README.md` for the problem description and examples
3. Try to solve it yourself — overwrite `solution.py` with your own code
4. Run `pytest` in that directory to check your solution

```bash
cd problems/01-arrays-and-hashing/easy/two-sum/
# Read the problem
cat README.md
# Write your solution (overwrite solution.py)
# Test it
pytest
```

### For Review

1. Read the `README.md` for the problem description
2. Read `solution.py` for the worked solution with complexity analysis
3. Run `pytest` to see the tests pass

### Offline Usage

This repository is designed to work **completely offline**:
- No external API calls
- No internet-dependent features
- All problem descriptions are stored locally in README.md files
- All test cases are self-contained
- The only dependency is `pytest` (install once before going offline)

```bash
# Before you go offline:
git clone https://github.com/richard7ao/neetcode-150.git
cd neetcode-150
pip install pytest

# Now you can go offline and practice!
pytest                    # run all tests
```

## Shared Library

The `lib/` directory provides shared type definitions that mirror what
LeetCode provides in their online judge:

- `ListNode` — singly linked list node + `build_linked_list()` / `linked_list_to_array()` helpers
- `TreeNode` — binary tree node + `build_tree()` / `tree_to_array()` / `find_node()` helpers
- `Node` — graph node + `build_graph()` / `graph_to_adjacency()` helpers

These are imported in solution and test files as needed:
```python
from lib import ListNode, build_linked_list, linked_list_to_array
from lib import TreeNode, build_tree, tree_to_array
from lib import Node, build_graph, graph_to_adjacency
```

## Attribution

- Problem list from [NeetCode 150](https://neetcode.io/practice)
- Solution code derived from [jomalonelondon/neetcode-solutions](https://github.com/jomalonelondon/neetcode-solutions) (Apache 2.0)
- Problem descriptions and test harnesses are original to this repository

## License

Apache 2.0 — see [LICENSE](./LICENSE)
