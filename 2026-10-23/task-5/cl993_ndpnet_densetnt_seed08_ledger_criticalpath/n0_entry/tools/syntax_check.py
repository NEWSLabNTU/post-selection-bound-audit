"""Parse each given Python file with ast (no import, no execution); print the file's SHA-256 and OK or the error."""
import ast, hashlib, sys
from pathlib import Path

bad = 0
for p in map(Path, sys.argv[1:]):
    data = p.read_bytes()
    try:
        ast.parse(data, filename=str(p))
        print('SYNTAX_OK', hashlib.sha256(data).hexdigest(), p)
    except SyntaxError as e:
        bad += 1
        print('SYNTAX_FAIL', p, e)
raise SystemExit(1 if bad else 0)
