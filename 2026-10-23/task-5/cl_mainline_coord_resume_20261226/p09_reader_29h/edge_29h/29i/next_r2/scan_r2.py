"""Static correction audit and direct-call inventory. No test imports."""
import ast
from hashlib import sha256
from pathlib import Path
import re

here = Path(__file__).resolve().parent
records = here / 'records'
lines = (records / 'commands.txt').read_text('utf8').splitlines()
paths = {}
with (records / 'scan.txt').open('x', encoding='utf8') as output:
    def check(label, actual, expected):
        print(label, 'observed', actual, 'expected', expected, file=output)
        if actual != expected:
            raise AssertionError(label)

    for line in lines[:29]:
        i, role, path = line.split(' ', 2)
        data = (here.parents[4] / path).read_bytes()
        paths[int(i)] = data
        print(i, role, sha256(data).hexdigest(), path, file=output)
    check('same fixture', paths[11] == paths[25], True)
    check('same expectations', paths[13].splitlines()[3:] == paths[26].splitlines()[3:], True)
    check('field correction only', paths[10].replace(b'actual.package, actual.keys,',
          b'actual.package_sha, actual.key_sha,') == paths[24], True)
    check('same eight pins', paths[27] == paths[29], True)
    check('complete run', paths[28].splitlines()[-1], b'RESULT: PASS')
    pattern = r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    check('command hits', [s for s in lines if s.startswith('>') and re.search(pattern, s)], [])
    for i in (24, 25):
        calls = {ast.unparse(c.func) for c in ast.walk(ast.parse(paths[i])) if isinstance(c, ast.Call)}
        blocked = {'unlink','rename','rmdir','remove','rmtree','system','eval','exec','connect','Popen','kill'}
        print(i, sorted(calls), file=output)
        check('direct call hits', sorted(c for c in calls if c.split('.')[-1] in blocked), [])
    print('RESULT: PASS', file=output)
