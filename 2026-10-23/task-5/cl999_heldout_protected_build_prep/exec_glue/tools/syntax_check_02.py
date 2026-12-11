"""Version 02 of syntax_check.py (adds compare_packages_02.py). Parse (ast only, no bytecode written) the CL999A Python files named below and print their digests."""
import ast
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
FILES = ['apply_heldout.py', 'tools/prep_rehearsal_inputs.py', 'tools/acceptance_checks.py', 'tools/compare_packages.py',
         'tools/compare_packages_02.py', 'tools/syntax_check_02.py',
         'tools/make_launch.py', 'tools/step0_check.py', 'tools/syntax_check.py']

bad = 0
for rel in FILES:
    data = (HERE / rel).read_bytes()
    try:
        ast.parse(data, filename=rel)
        state = 'OK'
    except SyntaxError as exc:
        state = f'SYNTAX ERROR {exc}'
        bad += 1
    print(hashlib.sha256(data).hexdigest(), rel, state)
print('SYNTAX', 'PASS' if not bad else 'FAIL')
sys.exit(1 if bad else 0)
