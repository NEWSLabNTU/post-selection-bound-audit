"""Syntax check without running. Usage: syntax.py <file.py> ..."""
import ast, sys
for f in sys.argv[1:]: ast.parse(open(f, encoding='utf-8').read()); print('syntax ok', f)
