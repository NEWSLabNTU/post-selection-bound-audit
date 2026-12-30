"""Record the stopped run. No import or execution of the checked code."""
import ast
from difflib import unified_diff
from hashlib import sha256
from pathlib import Path
import re

here = Path(__file__).resolve().parent
records = here / 'records'
lines = (records / 'commands.txt').read_text('utf8').splitlines()
with (records / 'scan.txt').open('x', encoding='utf8') as output:
    for line in lines[:30]:
        i, role, path = line.split(' ', 2)
        data = (here.parents[4] / path).read_bytes()
        print(i, role, sha256(data).hexdigest(), path, file=output)
    print('before/after equal observed', (records/'before.txt').read_bytes() ==
          (records/'after.txt').read_bytes(), 'expected True', file=output)
    pattern = r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    print('command hits observed', [s for s in lines if s.startswith('>') and re.search(pattern, s)],
          'expected []', file=output)
    with (here/'first.diff').open('x', encoding='utf8', newline='') as patch:
        for name in ('supply29i.py', 'check_supply.py'):
            src = (here/name).read_text('utf8')
            patch.writelines(unified_diff([], src.splitlines(True), '/dev/null', 'b/' + name))
            calls = {ast.unparse(c.func) for c in ast.walk(ast.parse(src)) if isinstance(c, ast.Call)}
            blocked = {'unlink','rename','rmdir','remove','rmtree','system','eval','exec','connect','Popen','kill'}
            print(name, sorted(calls), file=output)
            print('hits observed', sorted(c for c in calls if c.split('.')[-1] in blocked),
                  'expected []', file=output)
    for file, start, end in [(here.parents[4]/lines[16].split(' ',2)[2], 19, 26),
                             (here/'supply29i.py', 77, 82)]:
        for n, line in enumerate(file.read_text('utf8').splitlines(), 1):
            if start <= n <= end:
                print(file.name, n, line, file=output)
