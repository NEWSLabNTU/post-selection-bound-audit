"""Administrative inventory, local static scan and additive source diff."""
import ast
from hashlib import sha256
from pathlib import Path
import re

here = Path(__file__).resolve().parent
out = here / 'records'
lines = (out / 'commands.txt').read_text('utf8').splitlines()
data = {}
with (out / 'scan.txt').open('x', encoding='utf8') as stream:
    def check(label, actual, expected):
        print(label, 'observed', actual, 'expected', expected, file=stream, flush=True)
        if actual != expected:
            raise AssertionError(label)

    for line in lines[:32]:
        key, role, path = line.split(' ', 2)
        raw = (here.parents[4] / path).read_bytes()
        data[int(key)] = raw
        print(key, role, sha256(raw).hexdigest(), path, file=stream)
    check('11 pins before vs after', data[29] == data[32], True)
    check('bound files', len(data[29].splitlines()), 11)
    check('first result', data[30].splitlines()[-1], b'RESULT: PASS')
    check('first stderr bytes', len(data[31]), 0)
    print('observed/expected pairs', data[30].count(b' observed '), file=stream)
    pattern = r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    check('command hits', [s for s in lines if s.startswith('>') and re.search(pattern, s)], [])
    for key in (26, 27):
        calls = {ast.unparse(c.func) for c in ast.walk(ast.parse(data[key])) if isinstance(c, ast.Call)}
        blocked = {'unlink','rename','rmdir','remove','rmtree','system','eval','exec','connect','Popen','kill'}
        print(key, sorted(calls), file=stream)
        check('direct call hits', sorted(c for c in calls if c.split('.')[-1] in blocked), [])
    for folder in ('objects', 'admin'):
        for p in sorted((out / folder).rglob('*')):
            if p.is_file():
                print('fixture-2', p.relative_to(out), p.stat().st_size, file=stream)
    rows = data[26].splitlines(keepends=True)
    with (out / 'addition.diff').open('xb') as diff:
        diff.write(b'--- /dev/null\n+++ b/claim29i.py\n@@ -0,0 +1,%d @@\n' % len(rows))
        diff.writelines(b'+' + row for row in rows)
    print('RESULT: PASS', file=stream)
