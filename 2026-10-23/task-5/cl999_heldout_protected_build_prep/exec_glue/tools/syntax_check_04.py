"""Version 04 of syntax_check.py (adds cmpneg_02.py and claims_precheck.py; version 03 is kept). Parse (ast only, no bytecode written) the CL999A Python
files named below and print their digests."""
import ast
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
FILES = ['apply_heldout.py', 'apply_heldout_r2.py', 'load_heldout.py',
         'tools/prep_rehearsal_inputs.py', 'tools/prep_rehearsal_inputs_02.py',
         'tools/acceptance_checks.py', 'tools/acceptance_checks_02.py', 'tools/loader_controls.py',
         'tools/compare_packages.py', 'tools/compare_packages_02.py', 'tools/make_launch_02.py',
         'tools/step0_supp01_check.py', 'tools/syntax_check_03.py',
         'tools/cmpneg_02.py', 'tools/claims_precheck.py', 'tools/syntax_check_04.py']

bad = 0
for rel in FILES:
    path = HERE / rel
    if not path.exists():
        print('-' * 64, rel, 'NOT YET WRITTEN')
        continue
    data = path.read_bytes()
    try:
        ast.parse(data, filename=rel)
        state = 'OK'
    except SyntaxError as exc:
        state = f'SYNTAX ERROR {exc}'
        bad += 1
    print(hashlib.sha256(data).hexdigest(), rel, state)
print('SYNTAX', 'PASS' if not bad else 'FAIL')
sys.exit(1 if bad else 0)
