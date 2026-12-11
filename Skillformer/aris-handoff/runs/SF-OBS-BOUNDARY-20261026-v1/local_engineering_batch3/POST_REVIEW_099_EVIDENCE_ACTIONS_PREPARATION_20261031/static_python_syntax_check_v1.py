"""AST-parse the fixed local Python files; no imports or execution."""
import ast
import sys
from pathlib import Path


if len(sys.argv) < 2:
    raise SystemExit("usage: static_python_syntax_check_v1.py FILE...")
for name in sys.argv[1:]:
    path = Path(name)
    ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
print("AST_PARSE_PASS files=%d" % (len(sys.argv) - 1))
