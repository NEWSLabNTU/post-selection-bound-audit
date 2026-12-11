"""Verify the complete set of candidate members and the allowed scope of changes."""
import ast
import difflib
import hashlib
from pathlib import Path

OUT = Path(__file__).resolve().parent
NEW = OUT / 'amendment04'
OLD = OUT.parent / 'amendment04_revision10_candidate' / 'amendment04'
def files(directory):
    return {p.relative_to(directory).as_posix():p.read_bytes() for p in directory.rglob('*') if p.is_file()}

old, new = files(OLD), files(NEW)
removed = sorted(old.keys() - new.keys())
added = sorted(new.keys() - old.keys())
changed = sorted(n for n in old.keys() & new.keys() if old[n] != new[n])
print('removed expected [] observed', removed)
print('changed expected cl286_truth.py observed', changed)
print('added expected new tests exclusively observed', added)
assert not removed and changed == ['cl286_truth.py']
assert added and all(n.startswith('tests/') and n.endswith('.py') for n in added)
patched = new[changed[0]].splitlines(keepends=True)
original = old[changed[0]].splitlines(keepends=True)
ops = [op for op in difflib.SequenceMatcher(None, original, patched, autojunk=False).get_opcodes() if op[0] != 'equal']
assert len(ops)==1 and ops[0][0]=='insert'
_, start, _, first, end = ops[0]
assert 'receipt, result = worker(' in original[start-1].decode()
import textwrap
node, = ast.parse(textwrap.dedent(b''.join(patched[first:end]).decode())).body
assert ast.unparse(node.test) == "receipt['status'] == 'completed' and receipt.get('child_exitcode')"
assert len(node.body)==1 and ast.unparse(node.body[0]) == 'atomic_record(actual, receipt, replace=True)' and not node.orelse
print('stopped path expected unchanged observed conditional insertion restricted to completed receipts')
with (OUT/'CANDIDATE.diff').open('xb') as stream:
    for name in changed + added:
        stream.writelines(difflib.diff_bytes(difflib.unified_diff, old.get(name,b'').splitlines(True),new[name].splitlines(True),('revision10/'+name).encode(),('revision11/'+name).encode()))
with (OUT/'CANDIDATE_SHA256SUMS.txt').open('x',encoding='utf8') as stream:
    for name,body in sorted(new.items()):
        stream.write(hashlib.sha256(body).hexdigest()+'  '+name+'\n')
