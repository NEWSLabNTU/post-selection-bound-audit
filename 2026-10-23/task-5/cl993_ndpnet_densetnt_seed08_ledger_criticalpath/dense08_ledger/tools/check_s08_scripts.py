"""Syntax checks of the generated 133 scripts: bash -n on each, ast.parse on each embedded python heredoc, and the
supervise.sh text of launch08 compared line by line with launch07's after the seed/entry substitutions.

Usage: python -B check_s08_scripts.py <scripts dir> <launch07.sh>
"""
import ast
import re
import subprocess
import sys
from pathlib import Path

d, l07 = Path(sys.argv[1]), Path(sys.argv[2])
ok = True
for name in ('deploy_entry_s08_01.sh', 'launch08_01.sh', 'read08.sh'):
    text = (d / name).read_text(encoding='utf-8')
    r = subprocess.run(['bash', '-n', (d / name).as_posix()], capture_output=True, text=True)
    m = re.search(r"<<'PY'\n(.*?)\nPY\n", text, re.S)
    try:
        ast.parse(m.group(1))
        py = 'ast OK'
    except SyntaxError as e:
        py, ok = f'ast FAIL {e}', False
    ok = ok and r.returncode == 0
    print(name, 'bash -n rc', r.returncode, r.stderr.strip(), py)


def supervise(text):
    return re.search(r"script\.write_text\((?:'''|\\'\\'\\')(.*?)(?:'''|\\'\\'\\')\)", text, re.S).group(1)


s07 = supervise(l07.read_text(encoding='utf-8'))
s08 = supervise((d / 'launch08_01.sh').read_text(encoding='utf-8'))
expect = s07.replace('20261007', '20261008').replace('/entry/run_ledger_133.sh', '/entry_s08/run_ledger_133.sh')
same = expect == s08
ok = ok and same
print('supervise text equals launch07 after substitutions:', same)
print(s08)
print('RESULT', 'PASS' if ok else 'FAIL')
