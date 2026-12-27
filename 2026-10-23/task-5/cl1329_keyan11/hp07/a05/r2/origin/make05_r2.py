"""PC only. Research 11, HP07-a05 r2. Build the a05 bound archive from the a04 one.
r2 = make05.py without the projection save (withdrawn after the cross-family review, xreview\\REVIEW_A05_GPT.md).
The only change against a04 besides the rename is one sandbox variable in origin_outer.py.
Never loads a candidate module, never issues a run.

  1. rename HP07-a04 -> HP07-a05 and pair1303_a04 -> pair1303_a05 in every member;
  2. the one edit below (counted);
  3. every digest of a changed member that another member pins is carried forward,
     and at the end no member may still hold the old digest of a changed member.

usage: python -I -B make05_r2.py <T5> selftest   (no rename, no edit: must reproduce a04 byte for byte)
       python -I -B make05_r2.py <T5> build      (writes bound24_r2.zip, bindings.json, bound.diff)
"""
import ast, difflib, hashlib, io, json, sys, zipfile
from pathlib import Path

D = Path(__file__).resolve().parent
T = Path(sys.argv[1])
MODE = sys.argv[2]
assert MODE in ('selftest', 'build')
A4 = T / 'cl1329_hp_origin/a04'
H = lambda b: hashlib.sha256(b).hexdigest()


def put(n, b):
    with (D / n).open('xb') as f:
        f.write(b)
    print(n, len(b), H(b))


def dump(o):
    return (json.dumps(o, indent=2) + '\n').encode()


def readzip(b):
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        assert len(set(z.namelist())) == len(z.namelist())
        return {k: z.read(k) for k in z.namelist()}


def pack(m):
    b = io.BytesIO()
    with zipfile.ZipFile(b, 'w') as z:
        for n, raw in sorted(m.items()):
            z.writestr(zipfile.ZipInfo(n), raw)
    return b.getvalue()


def edit(s, a, b):
    assert s.count(a) == 1, (s.count(a), a)
    return s.replace(a, b)


def change(b):
    if MODE == 'selftest':
        return b
    return b.replace(b'HP07-a04', b'HP07-a05').replace(b'pair1303_a04', b'pair1303_a05')


def remap(b, m):
    for k, v in m.items():
        b = b.replace(k.encode(), v.encode())
    return b


def carry(old, new):
    """Carry digests forward until nothing moves."""
    seen = {k: {H(old[k])} for k in old if k in new}
    for rounds in range(12):
        cur = {k: H(new[k]) for k in seen}
        m = {p: cur[k] for k in seen for p in seen[k] if p != cur[k]}
        nxt = {k: remap(x, m) if k.endswith('.py') else x for k, x in new.items()}
        if nxt == new:
            return new, rounds
        for k in seen:
            seen[k].add(cur[k])
        new = nxt
    raise AssertionError('digest carry did not settle')


b = (A4 / 'bound24_r2.zip').read_bytes()
assert H(b) == '0db9c5d4a9bbe1036b69fa68deb4f8874784cb4394b4110b9bd2e70c49ddf280'
z = readzip(b)
B = 'cl1312_hp_origin/code_only.zip'
F = 'cl1312_hp_origin/files.json'
O = 'cl1312_hp_origin/origin_outer.py'
P = 'cl1307_hp_heldout/parent_r2.py'
v = readzip(z[B])
u = {k: change(x) for k, x in v.items() if k != 'files.json'}
assert len(z) == 22 and len(u) == 53
u, rounds = carry(v, u)
print('guest carry rounds', rounds)
files = {k: H(x) for k, x in sorted(u.items())}
u['files.json'] = (json.dumps(files, indent=1) + '\n').encode()
blob = pack(u)
tree = H((json.dumps(sorted(files.items()), separators=(',', ':')) + '\n').encode())
combo = 'cl1307_hp_combo/combo.py'
spec = json.loads(z['projection.json'])
projected = dict(MANIFEST=H(u['files.json']), TREE=tree, BUNDLE=H(blob), LINK=H(u['hp07_fd.py']),
                 OBJECTS=spec['projected']['OBJECTS'], combo=H(u[combo]), parent=H(u[P]))
mp = {spec['projected'][k]: x for k, x in projected.items()}
plan = change(z['PLAN.tsv'])
if MODE == 'build':
    assert plan.count(b'HP07-a05') == 18 and b'HP07-a04' not in plan
mp[H(z['PLAN.tsv'])] = H(plan)
w = {k: remap(change(x), mp) if k.endswith('.py') else x for k, x in z.items()}
w[B], w[F], w['PLAN.tsv'] = blob, u['files.json'], plan
if MODE == 'build':
    # cause of the a04 failure: torch 2.11 looks up the user name for its default cache folder
    # when deterministic mode is switched on, and the sandbox has no such user. The folder is
    # now named, inside the sandbox's private /tmp. No numeric effect (torch.compile is not used).
    w[O] = edit(w[O].decode(), "'TMPDIR':'/tmp',", "'TMPDIR':'/tmp','TORCHINDUCTOR_CACHE_DIR':'/tmp/torchinductor',").encode()
rows = []
for row in z['pins.tsv'].decode().splitlines():
    h, p = row.split('\t')
    n = p.replace('\\', '/')
    assert h == H(z[n])
    rows.append(H(w[n]) + '\t' + p + '\n')
w['pins.tsv'] = ''.join(rows).encode()
mp[H(z['pins.tsv'])] = H(w['pins.tsv'])
for k in w:
    if k.endswith('.py'):
        w[k] = remap(w[k], mp)
spec.update(plan=H(plan), pins=H(w['pins.tsv']), projected=projected)
for row in spec['modules'].values():
    row['sha256'] = H(w[row['path']])
if MODE == 'build':
    # server_call.py pins the digest of projection.json; projection.json may list server_call.py.
    assert not any('server_call' in k for k in spec['files']) and not any(r['path'] == 'server_call.py' for r in spec['modules'].values())
for k, row in spec['files'].items():
    n = 'pins.tsv' if k.endswith('pins.tsv') else k
    row['review_only'] = H(w[n] if n in w else u[n])
w['projection.json'] = dump(spec)
if MODE == 'build':
    w['server_call.py'] = edit(w['server_call.py'].decode(), H(z['projection.json']), H(w['projection.json'])).encode()

patch = []
for scope, old, new in [('guest', v, u), ('outer', z, w)]:
    for k, x in new.items():
        if k.endswith('.py'):
            ast.parse(x, feature_version=(3, 10))
            if MODE == 'build':
                assert b'HP07-a04' not in x and b'pair1303_a04' not in x, k
            for key, val in old.items():
                if val != new[key]:
                    assert H(val).encode() not in x, (k, key)
        if k != B and old.get(k) != x:
            path = scope + '/' + k
            patch.extend(difflib.unified_diff(old.get(k, b'').decode().splitlines(True), x.decode().splitlines(True), 'a/' + path, 'b/' + path))
for row in w['pins.tsv'].decode().splitlines():
    h, p = row.split('\t')
    assert h == H(w[p.replace('\\', '/')]), p
for d in spec['modules'].values():
    assert H(w[d['path']]) == d['sha256']
for k, row in spec['files'].items():
    n = 'pins.tsv' if k.endswith('pins.tsv') else k
    assert row['review_only'] == H(w[n] if n in w else u[n]), k
assert set(w) == set(z) and len(w) == 22 and set(u) == set(v)
assert json.loads(u['files.json']) == {k: H(x) for k, x in u.items() if k != 'files.json'}
bound = pack(w)
bindings = dict(projected, PLAN=H(plan), PINS=H(w['pins.tsv']), PROJECTION=H(w['projection.json']), BUNDLE24=H(bound),
                GRANT=spec['grant'], REVIEW=H(w['rhp21c.txt']), members={n: H(x) for n, x in w.items()})
if MODE == 'selftest':
    assert bound == b, 'selftest: archive differs from a04'
    assert dump(bindings) == (A4 / 'bindings.json').read_bytes(), 'selftest: bindings differ from a04'
    assert not patch
    print('SELFTEST PASS: a04 archive and bindings reproduced byte for byte', H(bound))
else:
    print('guest members', len(u), 'changed', len([k for k in u if v.get(k) != u[k]]))
    print('outer members', len(w), 'changed', len([k for k in w if z[k] != w[k]]))
    put('bound24_r2.zip', bound)
    put('bindings.json', dump(bindings))
    put('bound.diff', ''.join(patch).encode())
