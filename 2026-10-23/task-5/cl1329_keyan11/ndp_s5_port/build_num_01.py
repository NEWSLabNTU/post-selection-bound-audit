"""PC only, research 11, 2026-12-22. Builds, from verified original bytes, three folders under ndp_s5_port:
  old01/code   verbatim copy of the stopped S5 package (cl1330_keyan10/ndp/s5_staged/code, FILES.json b6dfe63e...);
  num01/code   the same package with the four speed-up files of the K6 a03 / DenseTNT T1 trees and their binding;
  pc01/code    num01 with the Linux compiled routine replaced by the Windows test stand-in (PC checks only).
Changes in num01 (nothing else differs; the build asserts it):
  1 cl298/cl240_core.py   00ddbf73 -> beca066f   (K6 a03 numeric tree)
  2 cl298/menu28.c, menu28.so  new 395f4d80 / ac6ce012   (K6 a03 numeric tree; same bytes as the DenseTNT T1 tree)
  3 womdr/draws.py        526e1b3d -> edc4aee1   (K6 a03 numeric tree)
  4 cl1084_g/candidate/reader_r2.py  1201d3d0 -> 520f92d4   (DenseTNT T1 join30 tree)
  5 dev35.tar.sha256: the two digest lines of 1 and 3 replaced, the two lines of 2 appended as in the DenseTNT trees
  6 main.py code(): "cl298/menu28.c","cl298/menu28.so" appended to the core key list, as in DenseTNT main_candidate_CL1318
  7 code.json recomputed from 1-6 (same key/value rule as main.code())
  8 parent.py, lane.py, admission.py (old dynamic parent/child scheduler) left out; the runner files come in a later build
FILES.json is regenerated for num01 and pc01.  Outputs are created exclusively; an existing folder stops the build.
usage: python -I -B build_num_01.py <T5 root>"""
import hashlib, json, shutil, sys
from pathlib import Path

T5 = Path(sys.argv[1]).resolve()
HOME = T5 / 'cl1329_keyan11/ndp_s5_port'
OLD = T5 / 'cl1330_keyan10/ndp/s5_staged/code'
A03 = T5 / 'cl1329_keyan11/newnum/a03/r0/numeric_a03'
J30 = T5 / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree'
DLL = HOME / 'dll/menu28_win.dll'
PKG_PIN = 'b6dfe63e19d39df5188bdaae8eda574161beca047d452a36bcf27663c323e604'
DEV = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
ENTRY = 'cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
READER = 'cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py'
DROP = ('parent.py', 'lane.py', 'admission.py')


def sha(b): return hashlib.sha256(b).hexdigest()


def need(ok, what):
    if not ok: raise SystemExit('STOP ' + what)


def take(p, h):
    b = p.read_bytes()
    need(sha(b) == h, 'digest %s' % p)
    return b


# 0 the original package, complete and exact
man = json.loads(take(OLD / 'FILES.json', PKG_PIN))
files = {p.relative_to(OLD).as_posix() for p in OLD.rglob('*') if p.is_file()}
need(files == set(man) | {'FILES.json'}, 'old inventory')
old = {k: take(OLD / k, h) for k, h in man.items()}
old['FILES.json'] = (OLD / 'FILES.json').read_bytes()

# 1-4 the speed-up files, from the named trees, with a cross-check of the duplicates
new = dict(old)
for k in DROP: del new[k]
del new['FILES.json']
src = {
    'tree/' + DEV + '/cl298/cl240_core.py': (A03 / DEV / 'cl298/cl240_core.py', '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40', 'beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138'),
    'tree/' + DEV + '/womdr/draws.py': (A03 / DEV / 'womdr/draws.py', '526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85', 'edc4aee1d9daab37eff39e51bbb8edecc86116e95ad5dfdb9976284e34c1ee90'),
    'tree/' + READER: (J30 / READER, '1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd', '520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e'),
    'tree/' + DEV + '/cl298/menu28.c': (A03 / DEV / 'cl298/menu28.c', None, '395f4d8000aa57024d13e7e542d9d3dd839a9ea9745d9dac0a81e0a207de77c4'),
    'tree/' + DEV + '/cl298/menu28.so': (A03 / DEV / 'cl298/menu28.so', None, 'ac6ce0125627f3d97ac9b668ba06835c26aca2f92cea1a2be0e006194104a459'),
}
changes = []
for k, (p, before, after) in src.items():
    need((sha(old[k]) if k in old else None) == before, 'before ' + k)
    new[k] = take(p, after)
    changes.append(dict(file=k, old=before, new=after, source=p.relative_to(T5).as_posix()))
for name in ('cl298/cl240_core.py', 'cl298/menu28.c', 'cl298/menu28.so', 'womdr/draws.py'):
    need(sha((J30 / DEV / name).read_bytes()) == sha((A03 / DEV / name).read_bytes()), 'K6 a03 and DenseTNT T1 differ: ' + name)

# 5 dev35.tar.sha256
lk = 'tree/' + DEV + '.tar.sha256'
lines = old[lk].decode('utf8').splitlines()
add = {'cl298/cl240_core.py': src['tree/' + DEV + '/cl298/cl240_core.py'][2], 'womdr/draws.py': src['tree/' + DEV + '/womdr/draws.py'][2]}
out = []
for line in lines:
    name = line[66:]
    if name in add:
        need(line[:64] == src['tree/' + DEV + '/' + name][1], 'list line ' + name)
        line = add.pop(name) + '  ' + name
    out.append(line)
need(not add, 'list lines found')
for name in ('cl298/menu28.c', 'cl298/menu28.so'):
    need(all(x[66:] != name for x in out), 'list already has ' + name)
    out.append(src['tree/' + DEV + '/' + name][2] + '  ' + name)
end = b'\n' if old[lk].endswith(b'\n') else b''
new[lk] = ('\n'.join(out)).encode('utf8') + end
changes.append(dict(file=lk, old=sha(old[lk]), new=sha(new[lk]), note='lines for cl240_core.py and draws.py replaced, menu28.c and menu28.so appended'))

# 6 main.py code(): bind the compiled files in the code identity
mk = 'tree/' + ENTRY + '/main.py'
a = b'"frozen/cl485_core.py","frozen/cl474_core.py"]:'
b = b'"frozen/cl485_core.py","frozen/cl474_core.py","cl298/menu28.c","cl298/menu28.so"]:'
need(old[mk].count(a) == 1, 'main key list')
new[mk] = old[mk].replace(a, b)
changes.append(dict(file=mk, old=sha(old[mk]), new=sha(new[mk]), note='code(): menu28.c and menu28.so appended to the core key list'))

# 7 code.json: same rule as main.code() (bound module files by digest; core members from dev35.tar.sha256)
ck = 'code.json'
code = json.loads(old[ck])
pre = 'cl436_womd_reader_implementation/'
members = {x[66:]: x[:64] for x in new[lk].decode('utf8').splitlines()}
before_keys = set(code)
for k in list(code):
    t = 'tree/' + k
    if k.startswith(pre + 's12/records/cl885_candidate_and_A/candidate/dev35/'):
        code[k] = members[k[len(pre + 's12/records/cl885_candidate_and_A/candidate/dev35/'):]]
    else:
        code[k] = sha(new[t])
for name in ('cl298/menu28.c', 'cl298/menu28.so'):
    code[pre + 's12/records/cl885_candidate_and_A/candidate/dev35/' + name] = members[name]
need(set(code) - before_keys == {pre + 's12/records/cl885_candidate_and_A/candidate/dev35/cl298/menu28.' + x for x in ('c', 'so')}, 'code keys')
was = json.loads(old[ck])
moved = sorted(k for k in code if was.get(k) != code[k])
new[ck] = json.dumps(code, sort_keys=True, separators=(',', ':')).encode()
changes.append(dict(file=ck, old=sha(old[ck]), new=sha(new[ck]), note='values changed: ' + ', '.join(moved)))


def write(root, data):
    need(not root.exists(), 'exists ' + str(root))
    for k, v in sorted(data.items()):
        p = root / k
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open('xb') as f: f.write(v)
    m = {k: sha(v) for k, v in sorted(data.items()) if k != 'FILES.json'}
    if 'FILES.json' not in data:
        raw = json.dumps(m, sort_keys=True, separators=(',', ':')).encode()
        with (root / 'FILES.json').open('xb') as f: f.write(raw)
    return sha((root / 'FILES.json').read_bytes()), len(m)


o = write(HOME / 'old01/code', old)
need(o[0] == PKG_PIN, 'old copy pin')
n = write(HOME / 'num01/code', new)
# PC stand-in: only the compiled routine, its list line and its code.json value differ from num01
pc = dict(new)
so = 'tree/' + DEV + '/cl298/menu28.so'
win = DLL.read_bytes()
pc[so] = win
pc[lk] = new[lk].replace(src[so][2].encode() + b'  cl298/menu28.so', sha(win).encode() + b'  cl298/menu28.so')
need(pc[lk] != new[lk], 'pc list line')
c2 = json.loads(new[ck])
c2[pre + 's12/records/cl885_candidate_and_A/candidate/dev35/cl298/menu28.so'] = sha(win)
pc[ck] = json.dumps(c2, sort_keys=True, separators=(',', ':')).encode()
p = write(HOME / 'pc01/code', pc)
rec = dict(kind='NDPNet S5 port, numeric tree build 01 (PC only)', old_package=PKG_PIN, old_files=o[1],
           num01_package=n[0], num01_files=n[1], pc01_package=p[0], pc01_files=p[1], dropped=list(DROP),
           changes=changes, pc_standin=dict(file=so, windows_dll=sha(win), source_c=src['tree/' + DEV + '/cl298/menu28.c'][2],
                                            list_sha=sha(pc[lk]), code_json=sha(pc[ck])))
with (HOME / 'BUILD_num01.json').open('x', encoding='utf8') as f:
    f.write(json.dumps(rec, indent=1, sort_keys=True) + '\n')
print(json.dumps(rec, indent=1, sort_keys=True))
