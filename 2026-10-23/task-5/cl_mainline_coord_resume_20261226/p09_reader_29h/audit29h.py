"""Local, bounded scan of this turn's direct command inventory and new source."""
import ast
from difflib import unified_diff
from hashlib import sha256
from pathlib import Path
import re

here = Path(__file__).resolve().parent
records = here / 'records'
scope = (records / 'scope.tsv').read_text('utf-8').splitlines()
commands = [s for s in scope if s.startswith('> ')]
pattern = r'(?i)(?:^|[|> ]+)(?:remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
hits = [s for s in commands if re.search(pattern, s)]
with (records / 'audit.txt').open('x', encoding='utf-8') as log:
    def compare(item, actual, expected):
        print(item, 'observed', actual, 'expected', expected, file=log)
        if actual != expected:
            raise AssertionError(item)

    compare('destructive or remote commands in normalized inventory', hits, [])
    compare('before and after', (records/'before.txt').read_bytes(),
            (records/'after.txt').read_bytes())
    for line in scope[1:29]:
        number, role, section, path = line.split('\t')
        source = Path(path)
        if not source.is_absolute():
            source = here.parents[1] / source
        print(number, role, section, sha256(source.read_bytes()).hexdigest(), path, file=log)
    with (here / 'delta29h.diff').open('x', encoding='utf-8', newline='') as delta:
        for name in ('reader29h.py', 'cases29h.py'):
            raw = (here / name).read_text('utf-8')
            delta.writelines(unified_diff([], raw.splitlines(True), '/dev/null', 'b/' + name))
            calls = [node for node in ast.walk(ast.parse(raw)) if isinstance(node, ast.Call)]
            blocked = {'unlink','rmdir','remove','move','rename','replace_file','rmtree',
                       'system','exec','eval','Popen','run','connect','send','kill','truncate'}
            if name == 'reader29h.py':
                blocked.update({'open','write','write_bytes','write_text','mkdir','once','Writer'})
            names = {ast.unparse(node.func) for node in calls}
            print(name, 'direct calls', sorted(names), file=log)
            compare(name, sorted(n for n in names if n.split('.')[-1] in blocked), [])
    print('RESULT: PASS', file=log)
