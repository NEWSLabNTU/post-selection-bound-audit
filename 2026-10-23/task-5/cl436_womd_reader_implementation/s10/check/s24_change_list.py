"""CL436 supplement 10, listing S24: every change of dev32 against dev29, as file:lines in dev32.

Read from the two tars. Lists members changed, added and removed, the changed line ranges in dev32, and for each range
the first changed line. It judges nothing.
"""
import difflib
import hashlib
import pathlib
import tarfile

S = pathlib.Path(__file__).resolve().parent.parent


def members(path):
    with tarfile.open(str(path)) as t:
        return {m.name: t.extractfile(m).read() for m in t.getmembers() if m.isfile()}


a, b = members(S.parent / 'exec/stage/dev29.tar'), members(S / 'stage/dev32.tar')
changed = sorted(k for k in a if k in b and a[k] != b[k])
added, removed = sorted(set(b) - set(a)), sorted(set(a) - set(b))
print('dev29', len(a), 'members | dev32', len(b), '| changed', len(changed), '| added', len(added), '| removed', len(removed),
      '| unchanged', len(set(a) & set(b)) - len(changed))
print('## changed')
for k in changed:
    x, y = a[k].decode('utf-8').splitlines(), b[k].decode('utf-8').splitlines()
    print(k, hashlib.sha256(a[k]).hexdigest()[:8], '->', hashlib.sha256(b[k]).hexdigest())
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        first = next((line.strip() for line in y[j1:j2] if line.strip()), '')
        print('   %s:%d-%d (%s, -%d +%d) %s' % (k, j1 + 1, max(j2, j1 + 1), op, i2 - i1, j2 - j1, first[:110]))
print('## added')
for k in added:
    print(k, hashlib.sha256(b[k]).hexdigest(), 'lines', len(b[k].decode('utf-8').splitlines()))
print('## removed')
for k in removed:
    print(k)
print('## frozen members (outside womdr/ and standin/) of dev29 compared', sum(not k.startswith(('womdr/', 'standin/')) for k in a),
      '| different', sum(b.get(k) != a[k] for k in a if not k.startswith(('womdr/', 'standin/'))))
print('## definitions in the new modules')
for k in ('womdr/projection_sign.py', 'womdr/projection_sign_joint.py', 'womdr/projection_bindings.py',
          'standin/entry_counted.py'):
    for i, line in enumerate(b[k].decode('utf-8').splitlines(), 1):
        if line.lstrip().startswith(('def ', 'class ')):
            print('   %s:%d %s' % (k, i, line.strip()))
