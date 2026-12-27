"""Synthetic PC check of host241/t1_rejoin3.py + t1_iso.py (research 11, 2026-12-25; owner ruling 10:24).
usage: test_rejoin_04.py <t1_rejoin3 sha256> <t1_iso sha256> <code root> <synthetic out> <its PC journal> <work, absent>
Inputs: the r13q walk (kit05 entry set r7, PC build pcl04): out_r13q_good01 and walk_r13q_good01.json.journal; three
seeds accepted, joint, main table and supplement complete; 25 invented windows, each L = 1 (no positive tie possible).
  G0  rejoin() without the isolation (the original projected.joint): the three files byte-identical to the walk's.
  G1  rejoin() with t1_iso installed: the three files byte-identical to the walk's and to G0; primary and supplement
      record bodies equal to the walk's; every block 'complete'; no post-hoc pair.
  V1  the main table (joint.json without 'extension') of G1 equals the walk's value by value (exact), and
  V2  the same comparison with one main-table number changed by 1e-12 reports exactly one difference (must fail).
  F1  a CL176 stop injected for every pair holding seed 20261007: main.joint completes; those pairs' cl176 is
      'not_output' with code cl176_positive_tie and a window count; their cl168, item11 and the other pair equal G1;
      ordinary, projection and the main table equal G1; the original projected.joint raises on the same input.
  F2  a CL168 stop injected for pair 20261006-20261008: that pair's cl168 'not_output', cl176 and item11 'not_run',
      both ratio directions 'not_run'; the other pairs equal G1; the main table equals G1.
  N1  a changed seed.json is refused before joint.json; N2 a wrong receipt likewise; N3 an existing folder refused."""
import hashlib, json, os, shutil, sys
from pathlib import Path

os.environ.update(CUDA_VISIBLE_DEVICES='', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
HERE = Path(__file__).resolve().parent
assert hashlib.sha256((HERE / 'host241/t1_rejoin3.py').read_bytes()).hexdigest() == sys.argv[1]
assert hashlib.sha256((HERE / 'host241/t1_iso.py').read_bytes()).hexdigest() == sys.argv[2]
NDPT1 = HERE.parent
T1 = NDPT1 / 'r3'
R5 = NDPT1 / 'r5'
T5 = NDPT1.parents[1]
PORT = T5 / 'cl1329_keyan11/ndp_s5_port'
NDP = T5 / 'cl1330_keyan10/ndp'
ENTRY = 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
P01_FILES = PORT / 'nl04/code/FILES.json'
HOST_BUILT = {'code.json', 'tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35.tar.sha256',
              'tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/menu28.so'}
code_root, src, src_j, work = (Path(a).resolve() for a in sys.argv[3:7])
assert not work.exists()
work.mkdir()
results = []


def sha(b):
    return hashlib.sha256(b).hexdigest()


def fixture(k):
    return sha(('fixture-only:' + k).encode())


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print('%s %s %s' % ('OK  ' if ok else 'FAIL', name, detail), flush=True)


pc_files = json.loads((code_root / 'FILES.json').read_bytes())
p01_files = json.loads(P01_FILES.read_bytes())
assert set(pc_files) == set(p01_files)
assert {k for k in pc_files if pc_files[k] != p01_files[k]} == HOST_BUILT
PC_CODE_JSON = sha((code_root / 'code.json').read_bytes())
PC_COMPACT = json.dumps(json.loads((code_root / 'code.json').read_bytes()), sort_keys=True, separators=(',', ':')).encode() + b'\n'
PC_READER = sha(PC_COMPACT)
PC_PACKAGE = sha((code_root / 'FILES.json').read_bytes())
sys.path[:0] = [str(R5 / 'entry37'), str(T1), str(NDPT1), str(code_root / ENTRY), str(code_root)]
import numpy as np
import entry37 as t
import bind_pc, training30, env_link_pc, accept30, flags31, fde33, win35, seal37
sys.path.insert(0, str(R5 / 'host241b'))
import t1_site as site
sys.path.insert(0, str(HERE / 'host241'))
import t1_rejoin3 as rj
import t1_iso as iso
import main
assert Path(rj.__file__).resolve() == HERE / 'host241/t1_rejoin3.py' and Path(iso.__file__).resolve() == HERE / 'host241/t1_iso.py'
bind_pc.CODE = code_root
bind_pc.CODE_JSON = PC_CODE_JSON
bind_pc.READER = t.READER = training30.READER = env_link_pc.READER = PC_READER
bind_pc.MATCH = dict(bind_pc.MATCH, package=PC_PACKAGE)
seeds = t.SEEDS
# walk_t1_r13q.py 175-190: configuration
source = (NDP.parent / 'records/numeric_sources_ndp_r2.json').read_bytes()
record = dict(host='241', versions='fixture', precision='fixture', layout='fixture',
              record_sha256=fixture('reader'), record_lines='fixture')
inv = env_link_pc.prepare(source, PC_COMPACT, record)
links = {k: fixture(k) for k in bind_pc.EXTERNAL}
links['numeric_inventory_sha256'] = sha(inv)
cfg, _ = bind_pc.fields()
cfg.update(links, training_status={str(s): 'available' for s in seeds}, review_only=False)
pin = main.identity(cfg)
code, header = t.version()
check('configuration identity = seed binding', all(json.loads((src / str(s) / 'seed.json').read_bytes())['binding'] == pin
                                                   for s in seeds), pin[:16])


class PCJournal(site.Journal):
    def __init__(self, path, attempt, session):
        self.path, self.attempt, self.session = Path(path), attempt, session
        self.path.mkdir()
        self.chain, self.stages = session, []

    def commit(self, name, body):
        data = site.wire(dict(attempt=self.attempt, session=self.session, previous=self.chain, stage=name, body=body))
        with open(self.path / name, 'xb') as f:
            f.write(data)
        (self.path / (name + '.done')).mkdir()
        self.chain = site.sha(data)
        self.stages.append(name)
        return self.chain


def body(jdir, name):
    return json.loads((jdir / name).read_bytes())['body']


LOGS = []
receipts = {s: body(src_j, 'accepted-%d' % s)['private'] for s in seeds}


def attempt(out_from, recs, new_name, with_iso):
    j = PCJournal(work / (new_name + '.journal'), 'NDPNet-T1-REHEARSAL-r00-rejoin', fixture('rejoin ' + new_name))
    takers = site.Consumers(j, lambda *a, **k: LOGS.append((a, k)))
    try:
        if with_iso:
            done = rj.rejoin(main, cfg, pin, header, out_from, recs, work / new_name, takers,
                             lambda *a, **k: LOGS.append((a, k)), iso, projected, None)
        else:
            done = rj.rejoin(main, cfg, pin, header, out_from, recs, work / new_name, takers,
                             lambda *a, **k: LOGS.append((a, k)))
        return 'ok', done, j, takers
    except Exception as e:
        return type(e).__name__ + ': ' + str(e)[:80], None, j, takers


NAMES = ('joint.json', 'restricted_summary.json', 'endpoint_aggregates/joint.json')
# G0: original extension
kind, done0, j0, k0 = attempt(src, receipts, 'G0', False)
check('G0 rejoin (original extension) completed', kind == 'ok', kind)
if kind == 'ok':
    for name in NAMES:
        check('G0 %s byte-identical to the walk' % name, (src / name).read_bytes() == (work / 'G0' / name).read_bytes())
# G1: isolated extension
import projected
original_joint = iso.install(projected)
check('G1 isolation installed on the module main.joint imports', projected.joint is not original_joint
      and sys.modules['projected'] is projected)
kind, done1, j1, k1 = attempt(src, receipts, 'G1', True)
check('G1 rejoin (isolated extension) completed', kind == 'ok', kind)
if kind == 'ok':
    for name in NAMES:
        a, b, c = (src / name).read_bytes(), (work / 'G1' / name).read_bytes(), (work / 'G0' / name).read_bytes()
        check('G1 %s byte-identical to the walk and to G0' % name, a == b == c, '%d bytes' % len(b))
    for name in ('primary', 'supplement'):
        check('G1 %s record body equal' % name, json.dumps(body(src_j, name), sort_keys=True) ==
              json.dumps(body(j1.path, name), sort_keys=True))
    check('G1 consumers', k1.taken == ['primary', 'supplement'], str(k1.taken))
    states = [v for p in done1['blocks'].values() for v in p.values()]
    check('G1 every block complete', states and all(v == 'complete' for v in states), str(done1['blocks']))
    check('G1 no post-hoc pair', done1['posthoc'] is not None and done1['posthoc'].get('pairs') == {}, str(done1['posthoc'])[:120])
    check('G1 no post-hoc file', not (work / 'G1' / 'posthoc_cl176.json').exists())


def leaves(x, path=''):
    if isinstance(x, dict):
        for k in sorted(x):
            yield from leaves(x[k], path + '/' + str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from leaves(v, path + '/' + str(i))
    else:
        yield path, x


def main_table(j):
    return {k: v for k, v in j.items() if k != 'extension'}


def differ(u, v):
    a, b = list(leaves(u)), list(leaves(v))
    if [p for p, _ in a] != [p for p, _ in b]:
        return None
    return sum(1 for (_, x), (_, y) in zip(a, b) if not (x == y and type(x) is type(y)))


base = json.loads((src / 'joint.json').read_bytes())
new = json.loads((work / 'G1' / 'joint.json').read_bytes())
n_leaves = len(list(leaves(main_table(base))))
check('V1 main table value by value: 0 differences', differ(main_table(base), main_table(new)) == 0,
      '%d leaves' % n_leaves)
bad = json.loads((work / 'G1' / 'joint.json').read_bytes())
first = next(p for p, x in leaves(main_table(bad)) if type(x) is float and x != 0)
node = bad
parts = first.strip('/').split('/')
for q in parts[:-1]:
    node = node[int(q)] if isinstance(node, list) else node[q]
last = int(parts[-1]) if isinstance(node, list) else parts[-1]
node[last] = node[last] * (1 + 1e-12)
check('V2 one number changed by 1e-12: exactly 1 difference (negative control)',
      differ(main_table(base), main_table(bad)) == 1, first)

# F1, F2: injected stops, on the products read back as rejoin() reads them
products, parts_ = [], {}
for s in seeds:
    p, parts_[s] = main.accepted(src, s, receipts[s], pin)
    products.append(p)
G1J = new
WR = projected.WR
real176, real168 = WR.cl176_run, WR.cl168_run


def fake176(A, sa, sb, *a, **k):
    if 20261007 in (sa, sb):
        raise WR.Stop('cl176_positive_tie', 'injected (test F1)')
    return real176(A, sa, sb, *a, **k)


def fake168(S, T, *a, **k):
    if (S['label'], T['label']) == ('20261006', '20261008'):
        raise WR.Stop('cl168_reconciliation', 'injected (test F2)')
    return real168(S, T, *a, **k)


def run_joint():
    iso.STATE['pairs'].clear()
    iso.STATE['capture'].clear()
    j = main.joint(cfg['model'], products, parts_)
    j.pop('_private_decomp')
    j['receipts'] = {str(s): receipts[s] for s in seeds}
    return json.loads(main.encode(j))


def canon(x):
    return json.dumps(x, sort_keys=True)


WR.cl176_run = fake176
try:
    jf = run_joint()
    ok = True
    hit = [k for k, v in jf['extension']['pairs'].items() if 20261007 in (v['source'], v['target'])]
    miss = [k for k in jf['extension']['pairs'] if k not in hit]
    for k in hit:
        c = jf['extension']['pairs'][k]['cl176']
        ok &= (c.get('status'), c.get('code'), c.get('reason')) == ('not_output', 'cl176_positive_tie', 'positive_tie') \
            and type(c.get('windows')) is int
        ok &= canon(jf['extension']['pairs'][k]['cl168']) == canon(G1J['extension']['pairs'][k]['cl168'])
        ok &= canon(jf['extension']['pairs'][k]['item11']) == canon(G1J['extension']['pairs'][k]['item11'])
    for k in miss:
        ok &= canon(jf['extension']['pairs'][k]) == canon(G1J['extension']['pairs'][k])
    check('F1 stopped pairs record only cl176; other blocks and pairs equal G1', ok and len(hit) == 2 and len(miss) == 1,
          'hit %s miss %s' % (hit, miss))
    check('F1 ordinary and projection equal G1', canon(jf['extension']['ordinary']) == canon(G1J['extension']['ordinary'])
          and canon(jf['extension']['projection']) == canon(G1J['extension']['projection']))
    check('F1 main table equals G1', differ(main_table(jf), main_table(G1J)) == 0)
    check('F1 window count recorded (0 on this L = 1 data)',
          all(jf['extension']['pairs'][k]['cl176']['windows'] == 0 for k in hit))
    try:
        original_joint(cfg['model'], products, matrix=None)
        check('F1 original projected.joint stops on the same input', False, 'no exception')
    except Exception as e:
        check('F1 original projected.joint stops on the same input', iso.word(e) == 'cl176_positive_tie', type(e).__name__)
finally:
    WR.cl176_run = real176

WR.cl168_run = fake168
try:
    jf = run_joint()
    pairs = jf['extension']['pairs']
    k = '20261006-20261008'
    p = pairs.get(k, {})
    ok = p.get('cl168', {}).get('status') == 'not_output' and p['cl168'].get('code') == 'cl168_reconciliation' \
        and p.get('cl176') == dict(status='not_run', after='cl168') and p.get('item11') == dict(status='not_run', after='cl168') \
        and all(v == dict(status='not_run', after='cl168') for v in p.get('ratio_stops', {}).values()) \
        and len(p.get('ratio_stops', {})) == 2
    others = [x for x in pairs if x != k]
    ok2 = all(canon(pairs[x]) == canon(G1J['extension']['pairs'][x]) for x in others)
    check('F2 the stopped pair records cl168 stop, dependents not_run', ok, canon(p)[:200] if not ok else '')
    check('F2 other pairs equal G1', ok2 and len(others) == 2, str(others))
    check('F2 main table equals G1', differ(main_table(jf), main_table(G1J)) == 0)
    check('F2 projection equals G1', canon(jf['extension']['projection']) == canon(G1J['extension']['projection']))
finally:
    WR.cl168_run = real168

# N1-N3
bad = work / 'N1_out'
shutil.copytree(src, bad)
d = json.loads((bad / '20261006' / 'seed.json').read_bytes())
d['checked'] = d['checked'] + 1
(bad / '20261006' / 'seed.json').write_bytes(json.dumps(d).encode())
kind, done, j2, k2 = attempt(bad, receipts, 'N1', True)
check('N1 changed seed.json refused before joint.json', kind != 'ok' and not (work / 'N1' / 'joint.json').exists()
      and k2.taken == [], kind)
wrong = dict(receipts)
wrong[20261007] = sha(b'not the receipt')
kind, done, j3, k3 = attempt(src, wrong, 'N2', True)
check('N2 wrong receipt refused before joint.json', kind != 'ok' and not (work / 'N2' / 'joint.json').exists()
      and k3.taken == [], kind)
(work / 'N3').mkdir()
kind, done, j4, k4 = attempt(src, receipts, 'N3', True)
check('N3 existing new folder refused', kind.startswith('Refused') and not any((work / 'N3').iterdir()), kind)

bad_ = [n for n, ok in results if not ok]
print('t1_rejoin3 %s t1_iso %s | checks %d | failed %d' % (sys.argv[1][:16], sys.argv[2][:16], len(results), len(bad_)))
print('RESULT:', 'PASS' if not bad_ else 'FAIL')
sys.exit(1 if bad_ else 0)
