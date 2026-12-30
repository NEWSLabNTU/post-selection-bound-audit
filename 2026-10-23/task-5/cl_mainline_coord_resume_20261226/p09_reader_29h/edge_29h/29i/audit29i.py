"""Local scope and call scan for the reader inventory increment."""
import ast
from difflib import unified_diff
from hashlib import sha256
from pathlib import Path
import re

here = Path(__file__).resolve().parent
records = here / 'records'
lines = (records / 'commands.txt').read_text('utf8').splitlines()
with (records / 'audit.txt').open('x', encoding='utf8') as out:
    def check(label, actual, expected):
        print(label, 'observed', actual, 'expected', expected, file=out)
        if actual != expected:
            raise AssertionError(label)

    for row in lines[:26]:
        number, role, path = row.split(' ', 2)
        data = (here.parents[3] / path).read_bytes()
        print(number, role, sha256(data).hexdigest(), path, file=out)
    check('pins', (records/'before.txt').read_bytes() == (records/'after.txt').read_bytes(), True)
    pattern = r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    check('command hits', [s for s in lines if s.startswith('>') and re.search(pattern, s)], [])
    with (here/'reader29i.diff').open('x', encoding='utf8', newline='') as patch:
        for name in ['locate_reader29i.py', 'check_locator.py']:
            source = (here/name).read_text('utf8')
            patch.writelines(unified_diff([], source.splitlines(True), '/dev/null', 'b/' + name))
            calls = {ast.unparse(c.func) for c in ast.walk(ast.parse(source)) if isinstance(c, ast.Call)}
            blocked = {'unlink','rename','rmdir','remove','rmtree','system','eval','connect','Popen','kill',
                       'current','lookup','observe','Writer','create','begin','use'}
            if name == 'locate_reader29i.py':
                blocked.update({'exec','open','read_bytes','write','write_bytes','write_text','mkdir','locate'})
            print(name, sorted(calls), file=out)
            check(name, sorted(c for c in calls if c.split('.')[-1] in blocked), [])
    print('RESULT: PASS', file=out)
