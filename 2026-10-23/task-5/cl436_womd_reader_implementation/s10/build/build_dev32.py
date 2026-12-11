"""CL436 supplement 10B: derive candidate dev32 from dev31.tar (a641b53b...) with rulings 2 and 3 and nothing else.

  governing/projection_sign/  the superseded amendment draft leaves the package; amendment 01 revision 2 takes its place
  womdr/projection_sign.py    ruling 3: small cells of the companion table keep only their count of supporting scenes
  womdr/projection_bindings.py  path and digest of the revised amendment; digest of the changed adapter
The joint module does not change. dev31 is only read and is verified before and after. All outputs are created exclusively.
"""
import ast
import difflib
import hashlib
import io
import pathlib
import sys
import tarfile

S10 = pathlib.Path(__file__).resolve().parents[1]
S = S10 / 'stage'
R = S10.parent
DEV31 = 'a641b53b648e86196df7eefc308ecf8c713c9f9e017057116cd4465e8e22d758'
DEV29 = 'c38b1237faa42c33ffea3220a83e316cbb785588707a8532c385d0704d5413bc'
B, H = 'womdr/projection_bindings.py', 'womdr/projection_sign.py'
G = 'governing/projection_sign/'
A0 = 'SPEC_WOMD_READER_v0_3_AMENDMENT_01_projection_sign.md'
A1 = 'SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md'
OLD_AMENDMENT = '79406ee0d811f367afb108090d363bc5c026625986096d1af494199375c27aea'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def members(blob):
    with tarfile.open(fileobj=io.BytesIO(blob)) as t:
        return {m.name: t.extractfile(m).read() for m in t.getmembers() if m.isfile()}


def verify_dev31():
    blob = (S / 'dev31.tar').read_bytes()
    need(sha(blob) == DEV31, 'dev31.tar digest')
    got = members(blob)
    lines = (S / 'dev31.tar.sha256').read_text(encoding='utf-8').splitlines()[1:]
    listed = {line[66:]: line[:64] for line in lines}
    need(listed == {k: sha(v) for k, v in got.items()}, 'dev31 digest list')
    tree = {p.relative_to(S / 'dev31').as_posix(): sha(p.read_bytes()) for p in (S / 'dev31').rglob('*') if p.is_file()}
    need(tree == listed, 'dev31 tree differs from its tar')
    return got


OUT = [S / n for n in ('dev32', 'dev32.tar', 'dev32.tar.sha256', 'dev32_vs_dev31.diff', 'dev32_vs_dev29.diff')]
need(not any(p.exists() for p in OUT), 'an output exists')
d31 = verify_dev31()
print('dev31 before: tar, list and tree agree on', len(d31), 'members')
new = dict(d31)
need(sha(new.pop(G + A0)) == OLD_AMENDMENT, 'superseded amendment digest')
new[G + A1] = (S10 / 'src' / A1).read_bytes()


def sub(rel, a, b):
    text = new[rel].decode('utf-8')
    need(text.count(a) == 1, 'replacement in %s: %r occurs %d times' % (rel, a[:60], text.count(a)))
    new[rel] = text.replace(a, b).encode('utf-8')


sub(H, '''class Support:
''', '''def withhold(cell, keys, units):
    """Amendment 01 revision 2, companion cells: these counts are not the cell's count of supporting scenes, and the
    reader's addendum-cell rule drops them, so a small cell gives none of them, also at zero support."""
    if units <= SUPPRESS_AT:
        for k in keys:
            cell[k] = None


class Support:
''')
sub(H, '''            hide(t, ('switch_rate', 'top_agreement', 'pooled', 'magnitude_motion', 'sign_motion'), t['top_windows'],
                 name, suppressed)
''', '''            hide(t, ('actions', 'switch_rate', 'top_agreement', 'pooled', 'magnitude_motion', 'sign_motion'),
                 t['top_windows'], name, suppressed)
            withhold(t, ('windows',), t['top_windows'])
''')
sub(H, '''                hide(t[corr], ('mean', 'median', 'q05', 'q25', 'q75', 'q95'), t[corr]['n'], '%s/%s' % (name, corr),
                     suppressed)
''', '''                hide(t[corr], ('mean', 'median', 'q05', 'q25', 'q75', 'q95'), t[corr]['n'], '%s/%s' % (name, corr),
                     suppressed)
                withhold(t[corr], ('excluded', 'too_few', 'constant'), t[corr]['n'])
''')
sub(H, '''                    for weight in ('action', 'window'):
''', '''                    hide(cell, ('actions',), cell['windows'], where, suppressed)
                    for weight in ('action', 'window'):
''')
sub(B, "'%s'" % (G + A0), "'%s'" % (G + A1))
sub(B, OLD_AMENDMENT, sha(new[G + A1]))
sub(B, sha(d31[H]), sha(new[H]))

changed = sorted(k for k in new if k in d31 and new[k] != d31[k])
added, removed = sorted(set(new) - set(d31)), sorted(set(d31) - set(new))
need(changed == sorted([B, H]) and added == [G + A1] and removed == [G + A0], 'members changed')
for rel in changed:
    ast.parse(new[rel].decode('utf-8'), rel)
text = new[G + A1].decode('utf-8')
need(OLD_AMENDMENT in text and text.count('```fields\n') == 1, 'revised amendment')

base = (R / 'exec/stage/dev29.tar').read_bytes()
need(sha(base) == DEV29, 'dev29.tar digest')
d29 = members(base)
need(all(new.get(k) == d29[k] for k in d29 if not k.startswith(('womdr/', 'standin/'))), 'a frozen member changed')


def diff(old, frm):
    out = []
    for k in sorted(set(old) | set(new)):
        if old.get(k) != new.get(k):
            out += difflib.unified_diff(old.get(k, b'').decode('utf-8').splitlines(True),
                                        new.get(k, b'').decode('utf-8').splitlines(True),
                                        '%s/%s' % (frm, k) if k in old else '/dev/null',
                                        'dev32/' + k if k in new else '/dev/null')
    return ''.join(out)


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
lines = ['%s  dev32.tar' % sha(blob)] + ['%s  %s' % (sha(d), k) for k, d in sorted(new.items())]
for p, body in ((OUT[2], '\n'.join(lines) + '\n'), (OUT[3], diff(d31, 'dev31')), (OUT[4], diff(d29, 'dev29'))):
    with open(str(p), 'x', encoding='utf-8', newline='\n') as f:
        f.write(body)

tree = {p.relative_to(OUT[0]).as_posix(): p.read_bytes() for p in OUT[0].rglob('*') if p.is_file()}
need(tree == new and members(blob) == new, 'dev32 tree or tar differs from what was built')
verify_dev31()
print('dev31 after: unchanged')
print('members', len(new), '| changed', len(changed), '| added', len(added), '| removed', len(removed), '| unchanged',
      len(set(new) & set(d31)) - len(changed))
for k in changed:
    print('  changed', k, sha(d31[k]), '->', sha(new[k]))
for k in added:
    print('  added  ', k, sha(new[k]))
for k in removed:
    print('  removed', k, sha(d31[k]))
print('against dev29: members', len(d29), '| changed', sum(new.get(k) != d29[k] for k in d29), '| added',
      len(set(new) - set(d29)))
print('dev32.tar', sha(blob))
