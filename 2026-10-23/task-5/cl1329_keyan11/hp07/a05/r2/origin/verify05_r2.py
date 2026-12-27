"""PC only. Research 11, HP07-a05 r2. Check of the built archive that does not use the builder's own carry
(cross-family review, finding 8): every 64-hex string in every text member is compared, position by position,
with the a04 member of the same name.

For each pair (old token, new token):
  - old token is the a04 digest of one or more a04 members (outer or guest): the new token must be the a05 digest
    of one of those same members, and if they now differ among themselves the position is listed as ambiguous;
  - old token is one of the derived values of projection.json (MANIFEST, TREE, BUNDLE ...) or the digest of the
    a04 bound archive: the new token must be the recomputed a05 value;
  - otherwise the token must be unchanged.
Also: both archives must hold the same member names and the same number of tokens per member.

usage: python -I -B verify05_r2.py <T5>
"""
import hashlib, io, json, re, sys, zipfile
from pathlib import Path

T = Path(sys.argv[1])
D = Path(__file__).resolve().parent
H = lambda b: hashlib.sha256(b).hexdigest()
HEX = re.compile(rb'(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])')


def load(p):
    b = p.read_bytes()
    z = zipfile.ZipFile(io.BytesIO(b))
    outer = {k: z.read(k) for k in z.namelist()}
    g = zipfile.ZipFile(io.BytesIO(outer['cl1312_hp_origin/code_only.zip']))
    guest = {k: g.read(k) for k in g.namelist()}
    return b, outer, guest


b4, o4, g4 = load(T / 'cl1329_hp_origin/a04/bound24_r2.zip')
b5, o5, g5 = load(D / 'bound24_r2.zip')
assert set(o4) == set(o5) and set(g4) == set(g5)
owners = {}
for scope, old, new in (('outer', o4, o5), ('guest', g4, g5)):
    for k in old:
        owners.setdefault(H(old[k]), set()).add(H(new[k]))
p4, p5 = json.loads(o4['projection.json'])['projected'], json.loads(o5['projection.json'])['projected']
files5 = {k: H(x) for k, x in g5.items() if k != 'files.json'}
tree5 = H((json.dumps(sorted(files5.items()), separators=(',', ':')) + '\n').encode())
assert p5['TREE'] == tree5 and p5['MANIFEST'] == H(g5['files.json']) and p5['BUNDLE'] == H(o5['cl1312_hp_origin/code_only.zip'])
assert p5['LINK'] == H(g5['hp07_fd.py']) and p5['OBJECTS'] == p4['OBJECTS']
assert json.loads(g5['files.json']) == files5 and o5['cl1312_hp_origin/files.json'] == g5['files.json']
derived = {p4[k]: p5[k] for k in p4}
derived[H(b4)] = H(b5)
n = dict(tokens=0, member=0, derived=0, same=0)
ambiguous, bad = [], []
for scope, old, new in (('outer', o4, o5), ('guest', g4, g5)):
    for k in sorted(old):
        if k.endswith('.zip'):
            continue
        a, c = HEX.findall(old[k]), HEX.findall(new[k])
        if len(a) != len(c):
            bad.append((scope, k, 'token count', len(a), len(c)))
            continue
        for i, (x, y) in enumerate(zip(a, c)):
            x, y = x.decode(), y.decode()
            n['tokens'] += 1
            if x in owners:
                n['member'] += 1
                if y not in owners[x]:
                    bad.append((scope, k, i, x[:12], y[:12]))
                elif len(owners[x]) > 1:
                    ambiguous.append((scope, k, i, x[:12], y[:12]))
            elif x in derived:
                n['derived'] += 1
                if y != derived[x]:
                    bad.append((scope, k, i, x[:12], y[:12], 'derived'))
            else:
                n['same'] += 1
                if y != x:
                    bad.append((scope, k, i, x[:12], y[:12], 'unexpected change'))
print('counts', n)
print('ambiguous positions (same a04 bytes, different a05 bytes)', len(ambiguous))
for row in ambiguous:
    print(' ', row)
print('bad', len(bad))
for row in bad:
    print(' ', row)
raise SystemExit(1 if bad or ambiguous else 0)
