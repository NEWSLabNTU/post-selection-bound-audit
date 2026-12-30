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

    for line in lines[:36]:
        key, role, path = line.split(' ', 2)
        raw = (here.parents[4] / path).read_bytes()
        data[int(key)] = raw
        print(key, role, sha256(raw).hexdigest(), path, file=stream)
    check('17 pins before vs after', data[33] == data[36], True)
    check('bound files', len(data[33].splitlines()), 17)
    check('first result', data[34].splitlines()[-1], b'RESULT: PASS')
    check('first stderr bytes', len(data[35]), 0)
    print('observed/expected pairs', data[34].count(b' observed '), file=stream)
    pattern = r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    check('command hits', [s for s in lines if s.startswith('>') and re.search(pattern, s)], [])
    for key in (30, 31):
        calls = {ast.unparse(c.func) for c in ast.walk(ast.parse(data[key])) if isinstance(c, ast.Call)}
        blocked = {'unlink','rename','rmdir','remove','rmtree','system','eval','exec','connect','Popen','kill'}
        print(key, sorted(calls), file=stream)
        tree = ast.parse(data[key])
        hits = sorted((c.lineno, ast.unparse(c.func)) for c in ast.walk(tree)
                      if isinstance(c, ast.Call) and ast.unparse(c.func).split('.')[-1] in blocked)
        check('all raw hits', hits, [] if key == 30 else [(135,'connect'),(137,'connect')])
        unresolved = list(hits)
        if key == 31:
            defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == 'connect']
            check('local definition', [n.lineno for n in defs], [127])
            fn, = defs
            check('body', (len(fn.body), type(fn.body[0]).__name__,
                          ast.unparse(fn.body[0].value.func)), (1,'Return','relay.load'))
            print('original definition', ast.unparse(fn), file=stream)
            check('other bindings', [n.lineno for n in ast.walk(tree)
                  if (isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store) and n.id=='connect')
                  or (isinstance(n,ast.alias) and (n.asname or n.name)=='connect')], [])
            unresolved = [h for h in hits if h not in [(135,'connect'),(137,'connect')]]
        check('unresolved direct hits', unresolved, [])
    for folder in ('objects', 'admin','locks','source'):
        for p in sorted((out / folder).rglob('*')):
            if p.is_file():
                print('fixture-2', p.relative_to(out), p.stat().st_size, file=stream)
    rows = data[30].splitlines(keepends=True)
    with (out / 'addition.diff').open('xb') as diff:
        diff.write(b'--- /dev/null\n+++ b/relay29n.py\n@@ -0,0 +1,%d @@\n' % len(rows))
        diff.writelines(b'+' + row for row in rows)
    print('RESULT: PASS', file=stream)
