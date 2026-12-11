"""CL436 supplement 10A items 1-2: derive candidate dev31 from dev30.tar (38d84eb4...) with fix A and nothing else.

Fix A: the S1 products carry the binding digests only; the release identity is unchanged in form and still carries the
coordinate-system confirmation. Three members change:
  womdr/projection_bindings.py    product_bindings(); the two adapter digests follow the changed adapters
  womdr/projection_sign.py        seed product: product_bindings()
  womdr/projection_sign_joint.py  comparison on reading and joint product: product_bindings()
dev30 (tree, tar, digest list) is only read, and is verified before and after. All outputs are created exclusively.
Stops if any other member differs, or if a changed file has any other changed line.
"""
import ast
import difflib
import hashlib
import io
import pathlib
import sys
import tarfile

S = pathlib.Path(__file__).resolve().parents[1] / 'stage'
R = S.parents[1]
DEV30 = '38d84eb4d6d4a77c880fa364b514012e37c299ca96e036a67a3879a6ddcf72f0'
DEV29 = 'c38b1237faa42c33ffea3220a83e316cbb785588707a8532c385d0704d5413bc'
B, H, J = 'womdr/projection_bindings.py', 'womdr/projection_sign.py', 'womdr/projection_sign_joint.py'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def members(blob):
    with tarfile.open(fileobj=io.BytesIO(blob)) as t:
        return {m.name: t.extractfile(m).read() for m in t.getmembers() if m.isfile()}


def verify_dev30():
    blob = (S / 'dev30.tar').read_bytes()
    need(sha(blob) == DEV30, 'dev30.tar digest')
    got = members(blob)
    lines = (S / 'dev30.tar.sha256').read_text(encoding='utf-8').splitlines()[1:]
    listed = {line[66:]: line[:64] for line in lines}
    need(listed == {k: sha(v) for k, v in got.items()}, 'dev30 digest list')
    tree = {p.relative_to(S / 'dev30').as_posix(): sha(p.read_bytes()) for p in (S / 'dev30').rglob('*') if p.is_file()}
    need(tree == listed, 'dev30 tree differs from its tar')
    return got


OUT = [S / n for n in ('dev31', 'dev31.tar', 'dev31.tar.sha256', 'dev31_vs_dev30.diff', 'dev31_vs_dev29.diff')]
need(not any(p.exists() for p in OUT), 'an output exists')
d30 = verify_dev30()
print('dev30 before: tar, list and tree agree on', len(d30), 'members')
new = dict(d30)


def sub(rel, a, b, count=1):
    text = new[rel].decode('utf-8')
    need(text.count(a) == count, 'replacement in %s: %r occurs %d times' % (rel, a[:60], text.count(a)))
    new[rel] = text.replace(a, b).encode('utf-8')


sub(H, 'bindings=PB.release_identity())', 'bindings=PB.product_bindings())')
sub(J, "doc['bindings'] != _clean(PB.release_identity())", "doc['bindings'] != _clean(PB.product_bindings())")
sub(J, "'bindings': PB.release_identity()}", "'bindings': PB.product_bindings()}")
sub(B, '''def evidence_files():
''', '''def product_bindings():
    """What the seed and joint products carry (spec amendment 01, row 285): the binding digests only."""
    return {k: v for k, v in release_identity().items() if k.endswith('_sha256')}


def evidence_files():
''')
for rel in (H, J):
    sub(B, "%r: %r," % (rel, sha(d30[rel])), "%r: %r," % (rel, sha(new[rel])))

changed = sorted(k for k in new if new[k] != d30[k])
need(set(new) == set(d30) and changed == sorted([B, H, J]), 'changed members %r' % changed)
per_file, diff = {}, []
for rel in changed:
    part = list(difflib.unified_diff(d30[rel].decode('utf-8').splitlines(True), new[rel].decode('utf-8').splitlines(True),
                                     'dev30/' + rel, 'dev31/' + rel))
    per_file[rel] = (sum(1 for x in part[2:] if x.startswith('-')), sum(1 for x in part[2:] if x.startswith('+')))
    diff += part
need(per_file == {B: (2, 7), H: (1, 1), J: (2, 2)}, 'changed lines %r' % per_file)
for rel in changed:
    ast.parse(new[rel].decode('utf-8'), rel)

base = (R / 'exec/stage/dev29.tar').read_bytes()
need(sha(base) == DEV29, 'dev29.tar digest')
d29 = members(base)
need(all(new[k] == d29[k] for k in d29 if not k.startswith(('womdr/', 'standin/'))), 'a frozen member changed')
full = []
for k in sorted(new):
    if d29.get(k) != new[k]:
        full += difflib.unified_diff(d29.get(k, b'').decode('utf-8').splitlines(True),
                                     new[k].decode('utf-8').splitlines(True), 'dev29/' + k, 'dev31/' + k)

for rel, data in sorted(new.items()):
    p = OUT[0] / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(str(p), 'xb') as f:
        f.write(data)
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
    for rel, data in sorted(new.items()):
        ti = tarfile.TarInfo(rel)
        ti.size, ti.mtime, ti.mode = len(data), 1700000000, 0o644
        t.addfile(ti, io.BytesIO(data))
blob = buf.getvalue()
with open(str(OUT[1]), 'xb') as f:
    f.write(blob)
lines = ['%s  dev31.tar' % sha(blob)] + ['%s  %s' % (sha(d), k) for k, d in sorted(new.items())]
for p, text in ((OUT[2], '\n'.join(lines) + '\n'), (OUT[3], ''.join(diff)), (OUT[4], ''.join(full))):
    with open(str(p), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)

tree = {p.relative_to(OUT[0]).as_posix(): p.read_bytes() for p in OUT[0].rglob('*') if p.is_file()}
need(tree == new and members(blob) == new, 'dev31 tree or tar differs from what was built')
verify_dev30()
print('dev30 after: unchanged')
print('members compared with dev30', len(new), '| changed', len(changed), '| unchanged', len(new) - len(changed))
for k in changed:
    print('  ', k, sha(d30[k]), '->', sha(new[k]), '| lines -%d +%d' % per_file[k])
print('members of dev29', len(d29), '| changed against dev29', sum(new[k] != d29[k] for k in d29),
      '| added', len(set(new) - set(d29)))
print('dev31.tar', sha(blob))
