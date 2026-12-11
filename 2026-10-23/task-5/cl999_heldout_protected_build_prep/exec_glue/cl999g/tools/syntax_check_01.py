"""CL999G supplement 01: compile (no execution) every .py under a directory; print name, digest, OK or the error line.
usage: python -I -B syntax_check_01.py DIR
"""
import hashlib
import sys
from pathlib import Path

bad = 0
for path in sorted(Path(sys.argv[1]).glob('*.py')):
    data = path.read_bytes()
    try:
        compile(data, path.name, 'exec', dont_inherit=True)
        status = 'OK'
    except SyntaxError as exc:
        status = 'SYNTAX ERROR line %s: %s' % (exc.lineno, exc.msg)
        bad += 1
    print('%-28s %s %s' % (path.name, hashlib.sha256(data).hexdigest()[:16], status))
print('SYNTAX %s' % ('PASS' if bad == 0 else 'FAIL'))
sys.exit(1 if bad else 0)
