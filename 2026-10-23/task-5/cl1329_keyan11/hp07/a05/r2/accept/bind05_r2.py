"""PC only. Research 11 acting as the HP07-a05 acceptance side (owner ruling 2026-12-19, question 3).
Method = research 10's a04/bind.py (a03 -> a04), applied a04 -> a05. Run from T5.

Text changes carried into the 18 installed files and the 5 scheduling files:
  HP07-a04 -> HP07-a05 (and the HP07_A04 / HP07a04 / pair1303_a04 spellings),
  KEYAN10_CL1329 / KEYAN10_HP07 -> KEYAN11_... (folders on 241 made by this session are named for it),
  "Research 10" -> "Research 11", and every digest that moved.
parent29.py additionally gets the a04 prior-state block (previous05.inc), the a05 owner record
and the a04 failure handback digest.

r2: same script for the r2 archive (environment fix only); previous05.inc pins the a04 records by digest.

usage: python -I -B cl1329_keyan11/hp07/a05/r2/accept/bind05_r2.py <bound sha256> <owner record sha256> <a04 handback sha256>
"""
from pathlib import Path
import sys, zipfile, hashlib, json, io, difflib

D = Path(__file__).resolve().parent
B = Path('cl1329_keyan10/a04/hp29')
J4 = Path('cl1329_keyan10/a04')
R = D.parent / 'origin'
BOUND, OWNER, HANDBACK = sys.argv[1:]


def sha(b): return hashlib.sha256(b).hexdigest()
def index(b): return dict(reversed(l.split('\t')) for l in b.decode().splitlines())


def contents(b):
    f = zipfile.ZipFile(io.BytesIO(b))
    return {k: f.read(k) for k in f.namelist()}


def put(p, b):
    p.parent.mkdir(exist_ok=True)
    if p.exists():
        assert p.read_bytes() == b, p
    else:
        with p.open('xb') as w:
            w.write(b)


raw = (B / 'FILES.tsv').read_bytes()
assert sha(raw) == 'b58bf882c9f79a814a590afe705cd74ce7c945e4e2224c136f9668af3ebcaf5a'
m = index(raw)
old = {}
for n, h in m.items():
    k = Path(n).name
    old[k] = (B / k).read_bytes()
    assert sha(old[k]) == h
z = 'bound24_r2.zip'
zb = (R / z).read_bytes()
assert sha(zb) == BOUND and len(zb) < 1048576
prev = contents(old[z])
now = contents(zb)
assert prev.keys() == now.keys() and len(now) == 22
assert {k: sha(b) for k, b in now.items()} == json.loads((R / 'bindings.json').read_bytes())['members']
assert prev['PLAN.tsv'].replace(b'HP07-a04', b'HP07-a05') == now['PLAN.tsv']
for n, h in index(now['pins.tsv']).items():
    assert sha(now[n.replace('\\', '/')]) == h, n
for d in json.loads(now['projection.json'])['modules'].values():
    assert sha(now[d['path']]) == d['sha256']
pins = {sha(old[z]): sha(zb), **{sha(prev[k]): sha(v) for k, v in now.items()}}
NAMES = [('HP07-a04', 'HP07-a05'), ('HP07_A04', 'HP07_A05'), ('HP07a04', 'HP07a05'), ('pair1303_a04', 'pair1303_a05'),
         ('KEYAN10_CL1329', 'KEYAN11_CL1329'), ('KEYAN10_HP07', 'KEYAN11_HP07'), ('Research 10', 'Research 11')]


def update(b):
    s = b.decode()
    for a, c in NAMES:
        s = s.replace(a, c)
    for a, h in pins.items():
        if a != h:
            s = s.replace(a, h).replace(a[:16], h[:16])
    return s.encode()


new = {z: zb}
order = 'registry24 prepare24_split split24 host24_r2 accept24_split load24 event241_r2 origin_inputs24 custody24 registrar24 coordinator24 supply25 quota26 hp25 disk26'.split()
for k in ['OWNER_HP24.txt', 'PC_OFF_241.txt'] + [k + '.py' for k in order]:
    b = old[k]
    new[k] = update(b) if k.endswith('.py') else b
    pins[sha(b)] = sha(new[k])
assert old.keys() == new.keys()
for k, b in new.items():
    if k.endswith('.py'):
        assert update(old[k]) == b, k
        compile(b, k, 'exec')
        text = b.decode()
        assert 'HP07-a04' not in text and 'KEYAN10' not in text and 'Research 10' not in text, k
        for name, ob in old.items():
            if ob != new[name]:
                assert sha(ob) not in text and sha(ob)[:16] not in text, (k, name)
assert len(new['registrar24.py']) == 2884
L = D / 'hp29'
rows = ''
diff = ''
for n, h in m.items():
    k = Path(n).name
    b = new[k]
    put(L / k, b)
    rows += sha(b) + '\t' + update(n.encode()).decode() + '\n'
    if k.endswith('.py'):
        diff += ''.join(difflib.unified_diff(old[k].decode().splitlines(True), b.decode().splitlines(True), fromfile='a/' + k, tofile='b/' + k))
out = {}
for k, b in [('FILES.tsv', rows.encode()), ('delta.diff', diff.encode())]:
    put(L / k, b)
    out['hp29/' + k] = sha(b)
    print(k, sha(b))
for k in ('parent29.py', 'receive29.py', 'schedule29.py', 'verify_order29.py', 'one29.src'):
    b = update((J4 / k).read_bytes())
    if k == 'parent29.py':
        v = '    ' + (D / 'previous05.inc').read_text().strip() + '\n'
        i = b.index(b'    uid=o[')
        b = b[:i] + v.encode() + b[i:]
        assert b.count(b'991d8671a299e1e1d0a03f401bf7e345974ff99fd41930f84a95004d946d8ada') == 1
        b = b.replace(b'991d8671a299e1e1d0a03f401bf7e345974ff99fd41930f84a95004d946d8ada', OWNER.encode())
        assert b.count(b'a5860c885fd0787bd289708a418e37915d287d814f69af99ed7e2fe73a6608c1') == 1
        b = b.replace(b'a5860c885fd0787bd289708a418e37915d287d814f69af99ed7e2fe73a6608c1', HANDBACK.encode())
        for n in (b'HP07-a04.coord', b'HP07-a03.coord', b'HP07-a02.coord', b'HP07-a01.coord'):
            assert b.count(n) == 1, n
        assert b.count(b"'HP07-a05.code','HP07-a05.coord','HP07-a05.slot24','pair1303_a05/HP07-a05'") == 1
    if k == 'verify_order29.py':
        b = b.replace(b'cl1329_keyan10/a04', b'cl1329_keyan11/hp07/a05/r2/accept').replace(b'cl1329_hp_origin/a04', b'cl1329_keyan11/hp07/a05/r2/origin')
    if k.endswith('.py'):
        compile(b, k, 'exec')
    put(D / k, b)
    out[k] = sha(b)
    print(k, sha(b))
for k in ('accept24_split', 'event241_r2', 'disk26', 'coordinator24', 'hp25', 'supply25', 'quota26'):
    out['hp29/' + k + '.py'] = sha(new[k + '.py'])
put(D / 'BIND05.json', (json.dumps(out, indent=1, sort_keys=True) + '\n').encode())
print('groups', sorted({r.split('\t')[1].split('/')[0] for r in rows.splitlines()}))
