# conftest.py — makes pytest treat each test file as a unique module
# by inserting the test file's directory at the front of sys.path.
# This avoids "import file mismatch" errors when multiple test_solution.py
# files exist in different directories.

import sys
from pathlib import Path

# Ensure repo root is importable for `from lib import ...`
repo_root = Path(__file__).parent
if str(repo_root) not in sys.path:
    sys.path.insert(0, str(repo_root))
