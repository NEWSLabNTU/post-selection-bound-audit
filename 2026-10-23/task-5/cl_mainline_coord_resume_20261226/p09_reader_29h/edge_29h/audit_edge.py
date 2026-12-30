"""Bounded local scan and diff for edge_29h."""
import ast
from difflib import unified_diff
from hashlib import sha256
from pathlib import Path
import re

here = Path(__file__).resolve().parent
records = here / 'records'
lines = (records / 'scope.txt').read_text('utf8').splitlines()
with (records / 'audit.txt').open('x', encoding='utf8') as out:
    def check(label, actual, expected):
        print(label, 'observed', actual, 'expected', expected, file=out)
        if actual != expected:
            raise AssertionError(label)

    for row in lines[:20]:
        number, role, path = row.split(' ', 2)
        data = (here.parents[2] / path).read_bytes()
        print(number, role, sha256(data).hexdigest(), path, file=out)
    check('pins', (records/'before.txt').read_bytes() == (records/'after.txt').read_bytes(), True)
    pattern = r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    check('command hits', [s for s in lines if s.startswith('>') and re.search(pattern, s)], [])
    for name in ['reader_edge29h.py', 'check_edge.py']:
        source = (here/name).read_text('utf8')
        calls = {ast.unparse(c.func) for c in ast.walk(ast.parse(source)) if isinstance(c, ast.Call)}
        blocked = {'unlink','rename','rmdir','remove','rmtree','system','exec','eval','connect','Popen','kill'}
        if name == 'reader_edge29h.py':
            blocked.update({'open','write','write_bytes','write_text','mkdir','Writer','once'})
        print(name, sorted(calls), file=out)
        check(name, sorted(c for c in calls if c.split('.')[-1] in blocked), [])
    with (here/'edge.diff').open('x', encoding='utf8', newline='') as patch:
        patch.writelines(unified_diff((here.parent/'reader29h.py').read_text('utf8').splitlines(True),
                                      (here/'reader_edge29h.py').read_text('utf8').splitlines(True),
                                      'a/reader29h.py', 'b/edge_29h/reader_edge29h.py'))
    print('RESULT: PASS', file=out)
