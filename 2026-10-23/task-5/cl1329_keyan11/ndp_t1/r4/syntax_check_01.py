"""Compile each named Python file without running it (research 11, 2026-12-23, PC only).
usage: syntax_check_01.py <file> [<file> ...]   RESULT: PASS when every file compiles."""
import sys
from pathlib import Path

bad = 0
for name in sys.argv[1:]:
    try:
        compile(Path(name).read_bytes(), name, 'exec')
        print('OK  ', name)
    except SyntaxError as exc:
        bad += 1
        print('FAIL', name, exc.lineno, exc.msg)
print('RESULT:', 'PASS' if not bad else 'FAIL')
sys.exit(1 if bad else 0)
