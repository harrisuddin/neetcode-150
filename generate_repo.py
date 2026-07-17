#!/usr/bin/env python3
"""
Generator script for the neetcode-150 repo.

Reads problem metadata from problems_data.py and generates:
  - Directory structure: problems/<category>/<difficulty>/<slug>/
  - README.md per problem (description + examples + constraints)
  - solution.py per problem (copied from joma source, cleaned up)
  - test_solution.py per problem (pytest harness)

Usage:
  python generate_repo.py --joma-dir /tmp/neetcode-eval/joma
"""

import argparse
import os
import re
import sys
from pathlib import Path


# ── helpers ──────────────────────────────────────────────────────────────────

def slugify(name: str) -> str:
    """Convert a problem name to a URL-friendly slug."""
    s = name.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def category_slug(cat: str) -> str:
    """Convert a category name to a directory-friendly slug with number prefix."""
    # Map category to number prefix
    CATEGORY_NUMBERS = {
        "Arrays & Hashing": "01",
        "Two Pointers": "02",
        "Sliding Window": "03",
        "Stack": "04",
        "Binary Search": "05",
        "Linked List": "06",
        "Trees": "07",
        "Tries": "08",
        "Heap / Priority Queue": "09",
        "Backtracking": "10",
        "Graphs": "11",
        "Advanced Graphs": "12",
        "1-D Dynamic Programming": "13",
        "2-D Dynamic Programming": "14",
        "Greedy": "15",
        "Intervals": "16",
        "Math & Geometry": "17",
        "Bit Manipulation": "18",
    }
    num = CATEGORY_NUMBERS.get(cat, "00")
    return f"{num}-{slugify(cat)}"


def difficulty_dir(diff: str) -> str:
    return diff.lower()


# ── Solution cleanup ─────────────────────────────────────────────────────────

def clean_solution(content: str) -> str:
    """Clean up a joma solution file for standalone use.

    - Uncomment type definitions (ListNode, TreeNode, Node)
    - Add typing imports if needed
    - Add lib imports if needed
    """
    lines = content.split("\n")
    cleaned = []
    skip_codestyle = False

    for line in lines:
        # Skip codestyle comments
        if "codestyle" in line.lower():
            continue
        cleaned.append(line)

    result = "\n".join(cleaned)

    # Handle triple-quoted comment blocks containing type definitions
    # These look like:
    #   """
    #   # Definition for a Node.
    #   class Node:
    #       def __init__(self, val = 0, neighbors = None):
    #           self.val = val
    #           self.neighbors = neighbors if neighbors is not None else []
    #   """
    # The class definition inside is NOT commented (it's inside a string),
    # but the "# Definition" line IS commented. We need to remove the triple
    # quotes and the "# Definition" comment, keeping the class definition.
    for type_name in ["ListNode", "TreeNode", "Node"]:
        # Match: """\n# Definition for a ...\nclass TypeName:\n...\n"""
        # The content between triple quotes has the class definition
        block_pattern = rf'"""\n# Definition[^\n]*\n(class {type_name}[\s\S]*?\n)"""'
        match = re.search(block_pattern, result)
        if match:
            full_match = match.group(0)
            class_def = match.group(1)
            result = result.replace(full_match, class_def)

    # Uncomment type definitions that are commented with #
    # Only uncomment the class definition and its immediately following methods
    # We do this by finding the class block and uncommenting it line by line
    for type_name in ["ListNode", "TreeNode", "Node"]:
        lines = result.split("\n")
        in_type_block = False
        result_lines = []
        for line in lines:
            stripped = line.lstrip()
            # Detect start of commented type definition
            if stripped.startswith(f"# class {type_name}"):
                in_type_block = True
                # Uncomment this line
                indent = line[: len(line) - len(stripped)]
                result_lines.append(indent + stripped[2:])
                continue

            if in_type_block:
                # If this line is a commented line (part of the type block)
                if stripped.startswith("# ") or stripped.startswith("#\t"):
                    indent = line[: len(line) - len(stripped)]
                    result_lines.append(indent + stripped[2:])
                    continue
                elif stripped.startswith("#") and not stripped.startswith("# "):
                    # Handle #method style (unlikely but safe)
                    indent = line[: len(line) - len(stripped)]
                    result_lines.append(indent + stripped[1:])
                    continue
                elif stripped == "#" or stripped == "":
                    # Empty comment or blank line — keep as empty
                    result_lines.append("")
                    continue
                else:
                    # Non-commented line — end of type block
                    in_type_block = False
                    result_lines.append(line)
                    continue
            else:
                result_lines.append(line)

        result = "\n".join(result_lines)

    # Detect what types are used
    needs_list = "List[" in result
    needs_optional = "Optional[" in result
    needs_dict_type = "Dict[" in result
    needs_tuple = "Tuple[" in result
    needs_list_node = "ListNode" in result and "class ListNode" not in result
    needs_tree_node = "TreeNode" in result and "class TreeNode" not in result
    needs_node = '"Node"' in result or "'Node'" in result or "-> Node" in result or "Node)" in result
    # More careful Node detection - only if Node is used as a type, not in comments
    needs_node = bool(re.search(r'(?:->\s*"?Node"?|"Node"\)|\)?\s*->\s*"?Node)', result))

    # Detect standard library imports that joma solutions often omit
    needs_deque = "deque(" in result or "deque()" in result or "collections.deque" in result
    needs_heapq = "heapq." in result
    needs_counter = "Counter(" in result or "collections.Counter" in result
    needs_defaultdict = "defaultdict(" in result or "collections.defaultdict" in result
    needs_ordereddict = "OrderedDict(" in result or "collections.OrderedDict" in result

    # Fix solutions that use `collections.X` when we import `from collections import X`
    if needs_deque:
        result = result.replace("collections.deque", "deque")
    if needs_counter:
        result = result.replace("collections.Counter", "Counter")
    if needs_defaultdict:
        result = result.replace("collections.defaultdict", "defaultdict")
    if needs_ordereddict:
        result = result.replace("collections.OrderedDict", "OrderedDict")

    # Build import line
    typing_imports = []
    if needs_list:
        typing_imports.append("List")
    if needs_optional:
        typing_imports.append("Optional")
    if needs_dict_type:
        typing_imports.append("Dict")
    if needs_tuple:
        typing_imports.append("Tuple")

    lib_imports = []
    if needs_list_node:
        lib_imports.append("ListNode")
    if needs_tree_node:
        lib_imports.append("TreeNode")
    if needs_node and not needs_list_node:
        lib_imports.append("Node")

    # Standard library imports
    stdlib_imports = []
    if needs_deque or needs_counter or needs_defaultdict or needs_ordereddict:
        from_collections = []
        if needs_deque:
            from_collections.append("deque")
        if needs_counter:
            from_collections.append("Counter")
        if needs_defaultdict:
            from_collections.append("defaultdict")
        if needs_ordereddict:
            from_collections.append("OrderedDict")
        stdlib_imports.append(f"from collections import {', '.join(from_collections)}")
    if needs_heapq:
        stdlib_imports.append("import heapq")

    # Check if typing imports already exist
    has_typing = "from typing import" in result

    # Check if lib imports already exist
    has_lib = "from lib" in result or "import lib"

    # Check if collections imports already exist
    has_collections = "from collections import" in result
    has_heapq = "import heapq" in result

    # Find insertion point (after docstring or at the top)
    insert_lines = []
    # Stdlib imports go first (before typing)
    for imp in stdlib_imports:
        if imp.startswith("from collections") and not has_collections:
            insert_lines.append(imp)
        elif imp.startswith("import heapq") and not has_heapq:
            insert_lines.append(imp)
    if typing_imports and not has_typing:
        insert_lines.append(f"from typing import {', '.join(typing_imports)}")
    if lib_imports and not has_lib:
        insert_lines.append(f"from lib import {', '.join(lib_imports)}")

    if insert_lines:
        # Find end of docstring if present
        if result.startswith('"""'):
            end = result.find('"""', 3)
            if end != -1:
                insert_pos = end + 3
                result = result[:insert_pos] + "\n\n" + "\n".join(insert_lines) + "\n" + result[insert_pos:]
            else:
                result = "\n".join(insert_lines) + "\n\n" + result
        else:
            result = "\n".join(insert_lines) + "\n\n" + result

    return result.strip() + "\n"


# ── README generation ────────────────────────────────────────────────────────

def generate_readme(prob: dict) -> str:
    """Generate the README.md content for a problem."""
    url_slug = prob.get("url_slug", slugify(prob["title"]))
    content = f"""# {prob["title"]}

| | |
|---|---|
| **LeetCode ID** | {prob["lc_id"]} |
| **Difficulty** | {prob["difficulty"]} |
| **Category** | {prob["category"]} |
| **Pattern** | {prob.get("pattern", "")} |
| **LeetCode URL** | https://leetcode.com/problems/{url_slug}/ |

## Problem

{prob["description"]}

## Examples

{prob["examples"]}

## Constraints

{prob["constraints"]}
"""

    if prob.get("time_complexity") or prob.get("key_idea"):
        content += f"""
## Solution

See [`solution.py`](./solution.py) for the implementation.

**Time Complexity:** {prob.get("time_complexity", "N/A")}

**Space Complexity:** {prob.get("space_complexity", "N/A")}

**Key Idea:** {prob.get("key_idea", "N/A")}
"""
    return content


# ── Test generation ──────────────────────────────────────────────────────────

def generate_test(prob: dict) -> str:
    """Generate the test_solution.py content for a problem."""
    test_body = prob["test_body"]
    # Parse the test_imports to extract what's imported from solution
    imports = prob.get("test_imports", "from solution import Solution")
    # Normalize any literal \n to actual newlines (subagents sometimes used \\n)
    imports = imports.replace("\\n", "\n")
    # Split imports on newlines — there may be lib imports too
    import_lines = imports.strip().split("\n")

    # Separate solution imports from lib imports
    solution_imports = []
    lib_imports = []
    other_imports = []
    for line in import_lines:
        line = line.strip()
        if not line:
            continue
        if line.startswith("from solution import"):
            # Extract the class names
            names = line.replace("from solution import", "").strip()
            solution_imports.append(names)
        elif line.startswith("from lib import"):
            lib_imports.append(line)
        else:
            other_imports.append(line)

    # Build the solution import via importlib (avoids module name collision)
    solution_names = ", ".join(solution_imports) if solution_imports else "Solution"
    importlib_code = f'''
# Load solution from this directory (avoids module name collision with other test_solution.py files)
import importlib.util
_solution_path = Path(__file__).parent / "solution.py"
_spec = importlib.util.spec_from_file_location("_solution", _solution_path)
_solution_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_solution_mod)
'''

    # Assign the imported names
    for names_str in solution_imports:
        for name in [n.strip() for n in names_str.split(",")]:
            importlib_code += f"{name} = _solution_mod.{name}\n"

    if not solution_imports:
        importlib_code += "Solution = _solution_mod.Solution\n"

    # Lib imports (these work fine via sys.path)
    lib_import_code = "\n".join(lib_imports) if lib_imports else ""
    other_import_code = "\n".join(other_imports) if other_imports else ""

    # Detect any `from solution import X` inside the test_body and add those names
    # This handles cases where the test_body has inline imports like `from solution import Node`
    body_solution_imports = re.findall(r'from solution import (\w+)', test_body)
    for name in body_solution_imports:
        if name not in [n.strip() for s in solution_imports for n in s.split(",")]:
            importlib_code += f"{name} = _solution_mod.{name}\n"
            # Replace the inline import in test_body with a pass-through
            test_body = test_body.replace(f"from solution import {name}", f"# {name} imported via importlib above")

    return f'''"""
Tests for {prob["title"]} (LeetCode {prob["lc_id"]})
{prob["category"]} / {prob["difficulty"]}
"""
import sys
from pathlib import Path

# Add repo root to path for lib imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent.parent))
{importlib_code}
{lib_import_code}
{other_import_code}

{test_body}
'''


# ── Category README generation ───────────────────────────────────────────────

CATEGORY_DESCRIPTIONS = {
    "Arrays & Hashing": "Hash maps and sets for O(1) lookups. The foundation — most interview problems start here.",
    "Two Pointers": "Two pointers moving through an array — either from opposite ends or at different speeds.",
    "Sliding Window": "Maintain a window of elements that satisfies a condition. Expand/contract the window as you iterate.",
    "Stack": "LIFO data structure. Monotonic stacks for next-greater/smaller element problems. Expression parsing.",
    "Binary Search": "Halve the search space each step. Works on sorted arrays, rotated arrays, and even answer spaces.",
    "Linked List": "Pointer manipulation. Floyd's cycle detection. Dummy heads for clean edge-case handling.",
    "Trees": "DFS and BFS traversal. BST properties. Tree construction from traversal orders.",
    "Tries": "Prefix trees for efficient string lookup. Auto-complete, word search, and prefix matching.",
    "Heap / Priority Queue": "Efficient access to min/max element. K-largest/smallest problems. Two-heap median tracking.",
    "Backtracking": "Explore all possibilities by building solutions incrementally. Undo choices when backtracking.",
    "Graphs": "DFS, BFS, Union-Find, and topological sort on adjacency lists/matrices.",
    "Advanced Graphs": "Shortest paths (Dijkstra, Bellman-Ford), MSTs (Prim, Kruskal), and Eulerian paths.",
    "1-D Dynamic Programming": "Linear state transitions. Each subproblem depends on a fixed number of previous states.",
    "2-D Dynamic Programming": "Grid and string DP. State depends on a 2D table of subproblems.",
    "Greedy": "Make the locally optimal choice at each step. Prove the greedy choice is safe.",
    "Intervals": "Merge, insert, and reason about overlapping intervals. Sorting + sweep line.",
    "Math & Geometry": "Number theory, matrix manipulation, and computational geometry.",
    "Bit Manipulation": "XOR tricks, bit counting, and arithmetic via bitwise operations.",
}


def generate_category_readme(cat_name: str, problems: list) -> str:
    """Generate the README.md for a category directory."""
    cslug = category_slug(cat_name)
    rows = []
    for i, p in enumerate(problems, 1):
        prob_slug = slugify(p["title"])
        diff_dir = difficulty_dir(p["difficulty"])
        rows.append(
            f"| {i} | [{p['title']}](./{diff_dir}/{prob_slug}/README.md) | {p['difficulty']} | {p.get('pattern', '')} |"
        )

    desc = CATEGORY_DESCRIPTIONS.get(cat_name, "")
    return f"""# {cat_name}

{desc}

## Problems

| # | Problem | Difficulty | Pattern |
|---|---------|-----------|---------|
{chr(10).join(rows)}

## How to Run Tests

```bash
# Run all tests in this category
pytest problems/{cslug}/

# Run tests for a specific difficulty
pytest problems/{cslug}/easy/

# Run tests for a specific problem
pytest problems/{cslug}/easy/{slugify(problems[0]["title"]) if problems else ""}/
```
"""


# ── Joma solution finding ────────────────────────────────────────────────────

def find_joma_solution(joma_dir: Path, lc_id: int) -> Path | None:
    """Find the Python solution file in the joma repo for a given LeetCode ID."""
    padded = f"{lc_id:04d}"
    for f in joma_dir.rglob("*.py"):
        if f.name.startswith(padded) or f.name.startswith(f"{lc_id}-"):
            return f
    return None


# ── Main generation logic ────────────────────────────────────────────────────

def generate_repo(joma_dir: Path, output_dir: Path, problems_data: list):
    """Generate the full repo structure."""
    # Group problems by category
    categories = {}
    for prob in problems_data:
        cat = prob["category"]
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(prob)

    total = 0
    # Generate each category
    for cat_name, problems in categories.items():
        cslug = category_slug(cat_name)
        cat_dir = output_dir / "problems" / cslug
        cat_dir.mkdir(parents=True, exist_ok=True)

        # Category README
        (cat_dir / "README.md").write_text(generate_category_readme(cat_name, problems))

        # Generate each problem
        for prob in problems:
            prob_slug = slugify(prob["title"])
            diff_d = difficulty_dir(prob["difficulty"])
            prob_dir = cat_dir / diff_d / prob_slug
            prob_dir.mkdir(parents=True, exist_ok=True)

            # README.md
            (prob_dir / "README.md").write_text(generate_readme(prob))

            # Solution from joma
            joma_file = find_joma_solution(joma_dir, prob["lc_id"])
            if joma_file and joma_file.exists():
                solution_content = joma_file.read_text()
                solution_content = clean_solution(solution_content)
                (prob_dir / "solution.py").write_text(solution_content)
            else:
                print(f"WARNING: No joma solution for LC {prob['lc_id']} ({prob['title']})")
                (prob_dir / "solution.py").write_text(
                    f'"""\nSolution for {prob["title"]} (LeetCode {prob["lc_id"]})\n"""\n\n# TODO: implement\n'
                )

            # Test file
            (prob_dir / "test_solution.py").write_text(generate_test(prob))
            total += 1

    print(f"Generated {total} problems across {len(categories)} categories")


# ── Entry point ──────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Generate the neetcode-150 repo structure")
    parser.add_argument("--joma-dir", type=Path, required=True, help="Path to cloned joma repo")
    parser.add_argument("--output-dir", type=Path, default=Path("."), help="Output directory")
    args = parser.parse_args()

    sys.path.insert(0, str(Path(__file__).parent))
    from problems_data import PROBLEMS

    generate_repo(args.joma_dir, args.output_dir, PROBLEMS)


if __name__ == "__main__":
    main()
