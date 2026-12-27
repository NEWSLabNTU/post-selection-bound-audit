"""Compile each given Python file without running or writing bytecode; print OK or the error per file."""
import sys
from pathlib import Path

bad = 0
for name in sys.argv[1:]:
    try:
        compile(Path(name).read_bytes(), name, 'exec')
        print('COMPILE_OK', name)
    except SyntaxError as e:
        bad += 1
        print('COMPILE_FAIL', name, e)
sys.exit(1 if bad else 0)
