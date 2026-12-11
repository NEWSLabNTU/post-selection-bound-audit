"""Static pre-scan of a record-test file (no execution): print every record_for call with its positional count and
keywords, and count calls that would collide with record_for's positional parameters or pass an unknown override.
usage: python scan_record_for_calls.py TEST_FILE
"""
import ast
from hashlib import sha256
from pathlib import Path
import sys

path = Path(sys.argv[1])
source = path.read_bytes()
tree = ast.parse(source.decode('utf-8'))
definition = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == 'record_for')
positional = [a.arg for a in definition.args.args]
keyword_only = [a.arg for a in definition.args.kwonlyargs]
overrides = None
for node in tree.body:
    if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'OVERRIDES' for t in node.targets):
        overrides = sorted(ast.literal_eval(node.value))
print('FILE', path.name, sha256(source).hexdigest())
print('DEFINITION positional', positional, 'keyword_only', keyword_only, 'OVERRIDES', overrides)
allowed = set(keyword_only) | set(overrides or [])
collisions = 0
calls = 0
for node in ast.walk(tree):
    if isinstance(node, ast.Call) and getattr(node.func, 'id', None) == 'record_for':
        calls += 1
        names = [k.arg for k in node.keywords]
        clash = [n for n in names if n in positional]
        unknown = [n for n in names if n not in allowed and n not in positional]
        bad = bool(clash) or bool(unknown) or len(node.args) != len(positional)
        collisions += bad
        print('CALL line', node.lineno, 'positional', len(node.args), 'keywords', names,
              'clash', clash, 'unknown', unknown, 'BAD' if bad else '')
print('CALLS', calls, 'COLLISIONS', collisions)
sys.exit(1 if collisions else 0)
