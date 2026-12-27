"""PC only. Research 11, HP07-a05. Build install05.sh (cold code only, 18 files in 4 new private folders on 241).
Method = research 10's a04/pack04.py, applied a04 -> a05, with the same cross-checks.

usage: python -I -B pack05.py <T5> <FILES.tsv sha256> <delta.diff sha256>
"""
from pathlib import Path
import ast, base64, io, json, zipfile, difflib, hashlib, re, sys

D = Path(__file__).resolve().parent
T = Path(sys.argv[1])
M, delta_pin = sys.argv[2:]
A = D.parent / 'accept'
J = T / 'cl1329_keyan10/a04'
P = A / 'hp29'
H = lambda b: hashlib.sha256(b).hexdigest()


def rd(n):
    return (P / n).read_bytes()


assert H((J / 'hp29/FILES.tsv').read_bytes()) == 'b58bf882c9f79a814a590afe705cd74ce7c945e4e2224c136f9668af3ebcaf5a'
assert H(rd('FILES.tsv')) == M and H(rd('delta.diff')) == delta_pin
groups = {}
flat = {}
for l in rd('FILES.tsv').decode().splitlines():
    h, p = l.split('\t')
    sub, n = p.split('/')
    assert re.fullmatch(r'[A-Za-z0-9._-]+', sub) and re.fullmatch(r'[\w.]+', n) and n not in flat
    b = rd(n)
    assert H(b) == h
    flat[n] = b
    groups.setdefault(sub, {})[n] = (h, base64.b64encode(b).decode())
assert len(flat) == 18 and sorted(map(len, groups.values())) == [1, 4, 6, 7]
assert ''.join(h + '\t' + d + '/' + n + '\n' for d in sorted(groups) for n, (h, _) in sorted(groups[d].items())).encode() == rd('FILES.tsv')
z = 'bound24_r2.zip'
assert flat[z] == (D / z).read_bytes() and H(flat[z]) == 'cced78fdeaac0926324ec7b53ef6a0588581c3106ed96a9ef68e805774a55f11'


def content(b):
    with zipfile.ZipFile(io.BytesIO(b)) as v:
        return {n: v.read(n) for n in v.namelist()}


old = {n: (J / 'hp29' / n).read_bytes() for n in flat}
inner = content(flat[z])
base = content(old[z])


def aliases(m, n):
    return {H(v): H(n[k]) for k, v in m.items() if v != n[k]}


mp = {**aliases(old, flat), **aliases(base, inner)}
NAMES = [(b'HP07-a04', b'HP07-a05'), (b'HP07_A04', b'HP07_A05'), (b'HP07a04', b'HP07a05'), (b'pair1303_a04', b'pair1303_a05'),
         (b'KEYAN10_CL1329', b'KEYAN11_CL1329'), (b'KEYAN10_HP07', b'KEYAN11_HP07'), (b'Research 10', b'Research 11')]


def normal(b):
    for x, y in NAMES:
        b = b.replace(x, y)
    for x, y in mp.items():
        b = b.replace(x.encode(), y.encode()).replace(x[:16].encode(), y[:16].encode())
    return b


delta = []
for n, b in flat.items():
    if n.endswith('.py'):
        assert normal(old[n]) == b, n
        ast.parse(b, feature_version=(3, 10))
        delta.extend(difflib.unified_diff(old[n].decode().splitlines(True), b.decode().splitlines(True), fromfile='a/' + n, tofile='b/' + n))
    elif n != z:
        assert b == old[n]
assert ''.join(delta).encode() == rd('delta.diff')
for n in ['receive29.py', 'schedule29.py', 'parent29.py', 'one29.src', 'OWNER.txt']:
    b = (A / n).read_bytes()
    print(n, H(b))
    if n.endswith('.py'):
        ast.parse(b, feature_version=(3, 10))
    if n in ('receive29.py', 'schedule29.py'):
        assert b == normal((J / n).read_bytes())
for n in ['accept24_split', 'load24', 'custody24']:
    t = ast.parse(flat[n + '.py'])
    table = next(ast.literal_eval(x.value) for x in t.body if isinstance(x, ast.Assign) and x.targets[0].id == 'PINS')
    for name, h in table.items():
        if '.' not in name:
            name += '.zip' if name == 'bound24_r2' else '.py'
        assert H(flat[name]) == h
for k, v in {'coordinator24': 'registrar24', 'registrar24': 'custody24', 'hp25': 'coordinator24 supply25', 'disk26': 'hp25 quota26',
             'event241_r2': 'load24 accept24_split', 'origin_inputs24': 'load24 event241_r2'}.items():
    for x in v.split():
        assert H(flat[x + '.py']).encode() in flat[k + '.py']
for k in ['hp25', 'supply25', 'disk26']:
    assert H(flat[k + '.py']).encode() in (A / ('parent29.py' if k == 'hp25' else 'receive29.py')).read_bytes()
assert len(flat['registrar24.py']) == 2884
assert {k.split('/')[0] for k in (x.split('\t')[1] for x in rd('FILES.tsv').decode().splitlines())} == {
    'HP07-a05.cold.' + H(flat['accept24_split.py'])[:16], 'HP07-a05.link.' + H(flat['event241_r2.py'])[:16],
    'KEYAN11_CL1329_HP_' + H(flat['disk26.py'])[:16], 'KEYAN11_CL1329_coord_hp_' + H(flat['coordinator24.py'])[:16]}
template = check = (T / 'cl1329_hp_origin/install.src').read_text()
assert H(template.encode()) == 'a78c1f7a787e7895fb14c8e3f1728139b8c431e753aab741e4f944f7eda8c35a'
template = re.sub(r'^need\(set\(G\)==.*$', "need(tuple(sorted(G))==" + repr(tuple(sorted(groups))) + ")", template, flags=re.M)
assert template != check and template.count("k.startswith('HP07-')") == 1
template = template.replace("k.startswith('HP07-')", "k.startswith('HP07-a05.')")
code = template.replace('@GROUPS@', repr(groups)).replace('@MAN@', M)
assert 'HP07-a04' not in code and 'KEYAN10' not in code and code.isascii()
ast.parse(code.split("<<'INSTALL'\n")[1].split('\nINSTALL')[0], feature_version=(3, 10))
with (D / 'install05.sh').open('xb') as f:
    f.write(code.encode())
print('install05.sh', H(code.encode()), sum(map(len, flat.values())))
