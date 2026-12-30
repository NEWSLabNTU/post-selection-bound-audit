"""Local-only inventory and static direct-call audit for 29N2."""
from pathlib import Path
from hashlib import sha256
import ast
import re

here = Path(__file__).resolve().parent
records = here / 'records'
rows = (records / 'commands.txt').read_text('utf8').splitlines()
raw = {}
with (records / 'scan.txt').open('x', encoding='utf8') as out:
    def check(key, observed, expected):
        print(key, 'observed', observed, 'expected', expected, file=out, flush=True)
        if observed != expected:
            raise AssertionError(key)

    for line in rows[:39]:
        i, role, path = line.split(' ',2)
        data = (here.parents[4] / path).read_bytes()
        raw[int(i)] = data
        print(i, role, sha256(data).hexdigest(), path, file=out)
    check('unchanged', raw[36] == raw[39], True)
    check('pin count', len(raw[36].splitlines()), 17)
    check('first exit evidence', raw[37].splitlines()[-1], b'RESULT: PASS')
    check('stderr', len(raw[38]), 0)
    print('observed/expected pairs', raw[37].count(b' observed '), file=out)
    pattern = r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    check('direct commands', [s for s in rows if s.startswith('>') and re.search(pattern,s)], [])
    for i in (33,34):
        calls = sorted((n.lineno,ast.unparse(n.func)) for n in ast.walk(ast.parse(raw[i]))
                       if isinstance(n,ast.Call))
        print(i, calls, file=out)
        blocked = {'unlink','rename','rmdir','remove','rmtree','system','eval','exec','connect','Popen','kill'}
        check('direct calls', [(line, f) for line,f in calls if f.split('.')[-1] in blocked], [])
    for part in ('objects','admin','locks'):
        for p in sorted((records/part).rglob('*')):
            if p.is_file():
                print('fixture-2', p.relative_to(records), p.stat().st_size, file=out)
    lines = raw[33].splitlines(keepends=True)
    with (records / 'addition.diff').open('xb') as diff:
        diff.write(b'--- /dev/null\n+++ b/bind29n2.py\n@@ -0,0 +1,%d @@\n' % len(lines))
        diff.writelines(b'+' + line for line in lines)
    print('RESULT: PASS', file=out)
