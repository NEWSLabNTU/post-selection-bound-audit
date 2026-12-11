"""Parse the named Python scripts without importing or running them.

usage: python -I -B check_syntax.py SCRIPT..."""
import ast, sys

for path in sys.argv[1:]:
    with open(path, encoding='utf-8') as f:
        ast.parse(f.read(), path)
    print('SYNTAX ok', path)
