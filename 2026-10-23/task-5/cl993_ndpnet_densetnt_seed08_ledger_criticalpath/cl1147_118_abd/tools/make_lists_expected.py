"""Build lists/ and code/expected.json for CL1147. Refuses to overwrite. Usage: python -B make_lists_expected.py [lists]
Sources: the two window lists of 12-11 (unchanged); digests of the code here; digests of the read-only inputs from the 118 read
records cl1147_read118_01.txt and _02.txt, each compared with an older source: the NDPNet files with the 12-11 bundle on the PC,
the zero job's entry and sources with its expected_02.json, the three NDPNet weights with their copies on the lab share."""
import hashlib, json, re, sys
from pathlib import Path
def put(p, b):
    if p.exists():
        assert p.read_bytes() == b, p
    else:
        p.open('xb').write(b)


H = Path(__file__).resolve().parents[1]; CP = H.parent; s256 = lambda b: hashlib.sha256(b).hexdigest()
r1 = (CP / 'n0_entry/records/cl1147_read118_01.txt').read_text(encoding='utf-8'); r2 = (CP / 'n0_entry/records/cl1147_read118_02.txt').read_text(encoding='utf-8')
rows = {r['window_id']: r for r in map(json.loads, (H / 'data/windows.jsonl').read_text(encoding='utf-8').splitlines())}; assert len(rows) == 5858
fh = (CP / 'ndp_hours118/code/first_hour_windows.txt').read_bytes(); sm = (CP / 'ndp_hours118/code/smoke_windows.txt').read_bytes()
assert s256(fh).startswith('6512bc47') and len(fh.split()) == 95
for n, b in (('first_hour_windows', fh), ('smoke_windows', sm)):
    put(H / f'lists/{n}.txt', b.replace(b'\r\n', b'\n'))  # same window ids, LF line ends
wins = fh.decode().split()


def size(w):
    n, L = len(rows[w]['roster']) - 1, len(rows[w]['outside'])
    return dict(main=1 + n + n * L + n, N1=n * L, N2=1 + n + n * L)


parts = [[] for _ in range(5)]; load = [0] * 5
for w in sorted(wins, key=lambda w: (-sum(size(w).values()), w)):
    i = load.index(min(load)); parts[i].append(w); load[i] += sum(size(w).values())
for i, p in enumerate(parts):
    put(H / f'lists/b_{i}.txt', ''.join(w + '\n' for w in sorted(p, key=wins.index)).encode())
fw = [5858, *(sum(size(w)[a] for w in wins) for a in ('main', 'N1', 'N2')), sum(size(w)['N1'] for w in wins)]
if sys.argv[1:] == ['lists']:
    print('lists', fw, load); sys.exit(0)
files = {f'{d}/{p.name}': s256(p.read_bytes()) for d in ('code', 'lists') for p in sorted((H / d).iterdir())}
for k in files:
    assert b'\r' not in (H / k).read_bytes(), k
assert files['code/n0_ledger_r4.py'] == 'b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461' and files['code/check_n1zero.py'].startswith('fb3fd819')
ab = {}
sec = r1.split('== NDPNet code of 12-11')[1].split('DEPS_LISTING')[0]
for d, p in re.findall(r'^([0-9a-f]{64})  ((?:entry|sources)/\S+)$', sec, re.M):
    assert s256((H / 'ref_s7' / p).read_bytes()) == d, p; ab[f'/home/thsxw/ndp_hours118_20261211/{p}'] = d
assert len(ab) == len([p for p in (H / 'ref_s7').rglob('*') if p.is_file() and p.parts[len(H.parts) + 1] != 'code'])
z = json.loads((CP / 'dense_n1zero118/code/expected_02.json').read_text()); sec = r1.split('== zero job')[1]; n = 0
for d, p in re.findall(r'^([0-9a-f]{64})  ((?:entry|sources)/\S+)$', sec, re.M):
    assert z['files'][p] == d, p; ab[f'/home/thsxw/dense_n1zero118_20261213/{p}'] = d; n += 1
assert n == len([k for k in z['files'] if k.startswith(('entry/', 'sources/'))]) == 16, n
ndp = {}
for d, p in re.findall(r'^([0-9a-f]{64})  (/home/thsxw/ndpnet_womd_prep_20261202/\S+)$', r1, re.M):
    ab[p] = d; s = p.split('/')[-2]
    if p.endswith('epoch32.ckpt'):
        nas = re.search(r'^([0-9a-f]{64})  \S+private_ndpnet_s%s_\d+/epoch32\.ckpt$' % s[-2:], r1, re.M)[1]; assert nas == d, s
        ndp[s] = dict(path=p, sha256=d)
assert sorted(ndp) == ['20261006', '20261007', '20261008'] and len({v['sha256'] for v in ndp.values()}) == 3
w = z['weights']['20261006']; ab[w['path']] = w['sha256']
ab['/home/thsxw/dense_x118_20261211/run/N1_0.sqlite'] = re.search(r'^([0-9a-f]{64})  /home/thsxw/dense_x118_20261211/run/N1_0\.sqlite$', r2, re.M)[1]
deps = re.search(r'^DEPS C ([0-9a-f]{64})$', r2, re.M)[1]; assert re.search(r'^DEPS en_US\.UTF-8 90d56f62e95dc7868b6184cafa7ecdc8546428d666e0dc28b551b6655978a885$', r2, re.M)
per = 3305.6; sizes = dict(A=6 * 23_552_000, B=sum(fw[1:4]) * per, D=6 * fw[4] * per, checks=3 * 6 * per * 300); total = sum(sizes.values()); assert total < 2_000_000_000, total
exp = dict(windows=5858, table_sha256='7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90', entry_r4=files['code/n0_ledger_r4.py'], line=32_000_000_000, forwards=fw, ndpnet=ndp,
           deps_files=int(re.search(r'^DEPS_LISTING \S+ files (\d+)', r1, re.M)[1]), deps_listing_c_locale=deps, files=files, absolute=ab)
(H / 'code/expected.json').open('xb').write(json.dumps(exp, indent=1).encode())
print('forwards A pass, B main N1 N2, D process', fw, 'B total', sum(fw[1:4])); print('B parts windows', [len(p) for p in parts], 'forwards', load); print('bytes to write', {k: round(v / 1e9, 3) for k, v in sizes.items()}, 'total GB', round(total / 1e9, 3))
print('absolute files', len(ab)); print('expected.json', s256((H / 'code/expected.json').read_bytes()))
