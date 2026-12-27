"""Synthetic check of host241/t1_rejoin2.rejoin(), the NDPNet T1 post-read joint recovery (research 11, 2026-12-23, PC
only; window ids 'fixture...', no real data).
usage: test_rejoin_03.py <t1_rejoin2.py sha256> <code root> <synthetic out> <its PC journal> <work folder, must not exist>
Inputs: the r8q walk's outputs (out_r8q_good01) and journal (walk_r8q_good01.json.journal): three seeds accepted, the
joint, the main table and the supplement complete.  The configuration is rebuilt exactly as walk_t1_r8q.py lines 84-153
build it (PC build, its reader pins, fixture links), so its identity must equal the binding in each seed.json.
  G1  rejoin() from the three on-disk seeds into a new folder: joint.json, restricted_summary.json and
      endpoint_aggregates/joint.json byte-identical to the walk's; the new 'primary' and 'supplement' records' bodies
      equal to the walk's; only files under the code root, the synthetic out and the work folder were opened.
  N1  one seed.json byte changed (copy of the out): refused at main.accepted, before joint.json; no consumer called.
  N2  a wrong receipt for seed 2: refused the same way.
  N3  the new folder already exists: refused before anything is read."""
import hashlib, json, os, shutil, sys
from copy import deepcopy
from pathlib import Path

os.environ.update(CUDA_VISIBLE_DEVICES='', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
HERE = Path(__file__).resolve().parent
assert hashlib.sha256((HERE / 'host241/t1_rejoin2.py').read_bytes()).hexdigest() == sys.argv[1]
NDPT1 = HERE.parent
T1 = NDPT1 / 'r3'
T5 = NDPT1.parents[1]
PORT = T5 / 'cl1329_keyan11/ndp_s5_port'
NDP = T5 / 'cl1330_keyan10/ndp'
ENTRY = 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
P01_FILES = PORT / 'nl04/code/FILES.json'
HOST_BUILT = {'code.json', 'tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35.tar.sha256',
              'tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/menu28.so'}
code_root, src, src_j, work = (Path(a).resolve() for a in sys.argv[2:6])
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


OPENED = []
WATCH = [False]


def hook(event, args):
    if WATCH[0] and event == 'open' and args and isinstance(args[0], (str, bytes, os.PathLike)):
        OPENED.append(os.path.abspath(os.fsdecode(args[0])))


sys.addaudithook(hook)
# walk_t1_r8q.py 84-131: PC build check and pins
pc_files = json.loads((code_root / 'FILES.json').read_bytes())
p01_files = json.loads(P01_FILES.read_bytes())
assert set(pc_files) == set(p01_files)
assert {k for k in pc_files if pc_files[k] != p01_files[k]} == HOST_BUILT
PC_CODE_JSON = sha((code_root / 'code.json').read_bytes())
PC_COMPACT = json.dumps(json.loads((code_root / 'code.json').read_bytes()), sort_keys=True, separators=(',', ':')).encode() + b'\n'
PC_READER = sha(PC_COMPACT)
PC_PACKAGE = sha((code_root / 'FILES.json').read_bytes())
R4 = NDPT1 / 'r4'
sys.path[:0] = [str(R4 / 'entry32'), str(T1), str(NDPT1), str(code_root / ENTRY), str(code_root)]
import numpy as np
import entry32 as t
import bind_pc, training30, env_link_pc, accept30, flags31, fde33
sys.path.insert(0, str(R4 / 'host241'))
import t1_site as site
import t1_rejoin2 as rj
import main
bind_pc.CODE = code_root
bind_pc.CODE_JSON = PC_CODE_JSON
bind_pc.READER = t.READER = training30.READER = env_link_pc.READER = PC_READER
bind_pc.MATCH = dict(bind_pc.MATCH, package=PC_PACKAGE)
seeds = t.SEEDS
# walk_t1_r8q.py 139-153: configuration
source = (NDP.parent / 'records/numeric_sources_ndp_r2.json').read_bytes()
reader = PC_COMPACT
record = dict(host='241', versions='fixture', precision='fixture', layout='fixture',
              record_sha256=fixture('reader'), record_lines='fixture')
inv = env_link_pc.prepare(source, reader, record)
links = {k: fixture(k) for k in bind_pc.EXTERNAL}
links['numeric_inventory_sha256'] = sha(inv)
cfg, _ = bind_pc.fields()
cfg.update(links, training_status={str(s): 'available' for s in seeds}, review_only=False)
pin = main.identity(cfg)
code, header = t.version()
check('configuration identity = seed binding', all(json.loads((src / str(s) / 'seed.json').read_bytes())['binding'] == pin
                                                   for s in seeds), pin[:16])


class PCJournal(site.Journal):
    # walk_t1_r8q.py 250-264: same record bytes and chain, plain files.
    def __init__(self, path, attempt, session):
        self.path, self.attempt, self.session = Path(path), attempt, session
        self.path.mkdir()
        self.chain, self.stages = session, []

    def commit(self, name, body):
        data = site.wire(dict(attempt=self.attempt, session=self.session, previous=self.chain, stage=name, body=body))
        with open(self.path / name, 'xb') as f:
            f.write(data)
        assert (self.path / name).read_bytes() == data
        (self.path / (name + '.done')).mkdir()
        self.chain = site.sha(data)
        self.stages.append(name)
        return self.chain


def body(jdir, name):
    return json.loads((jdir / name).read_bytes())['body']


LOGS = []
receipts = {s: body(src_j, 'accepted-%d' % s)['private'] for s in seeds}


def attempt(out_from, recs, new_name):
    j = PCJournal(work / (new_name + '.journal'), 'NDPNet-T1-REHEARSAL-r00-rejoin', fixture('rejoin ' + new_name))
    takers = site.Consumers(j, lambda *a, **k: LOGS.append((a, k)))
    try:
        done = rj.rejoin(main, cfg, pin, header, out_from, recs, work / new_name, takers, lambda *a, **k: LOGS.append((a, k)))
        return 'ok', done, j, takers
    except Exception as e:
        return type(e).__name__ + ': ' + str(e)[:80], None, j, takers


# G1
OPENED.clear()
WATCH[0] = True
kind, done, j1, k1 = attempt(src, receipts, 'G1')
WATCH[0] = False
check('G1 rejoin completed', kind == 'ok', kind if kind != 'ok' else json.dumps(done)[:160])
if kind == 'ok':
    for name in ('joint.json', 'restricted_summary.json', 'endpoint_aggregates/joint.json'):
        a, b = (src / name).read_bytes(), (work / 'G1' / name).read_bytes()
        check('G1 %s byte-identical' % name, a == b, '%d bytes' % len(b))
    for name in ('primary', 'supplement'):
        check('G1 %s record body equal' % name, json.dumps(body(src_j, name), sort_keys=True) ==
              json.dumps(body(j1.path, name), sort_keys=True))
    check('G1 consumers', k1.taken == ['primary', 'supplement'], str(k1.taken))
    allowed = [str(code_root), str(src), str(work), sys.prefix, str(NDPT1)]
    outside = sorted({p for p in OPENED if not any(p.startswith(a) for a in allowed)})
    check('G1 opened only code, synthetic out, work, interpreter', not outside, str(outside[:5]))
    check('G1 no reservation or truth source used', not any('reserve' in str(x) for x in LOGS))

# N1
bad = work / 'N1_out'
shutil.copytree(src, bad)
d = json.loads((bad / '20261006' / 'seed.json').read_bytes())
d['checked'] = d['checked'] + 1   # version 3: a real change (version 2 re-serialized to the same bytes)
(bad / '20261006' / 'seed.json').write_bytes(json.dumps(d).encode())
assert (bad / '20261006' / 'seed.json').read_bytes() != (src / '20261006' / 'seed.json').read_bytes()
kind, done, j2, k2 = attempt(bad, receipts, 'N1')
check('N1 changed seed.json refused before joint.json', kind != 'ok' and not (work / 'N1' / 'joint.json').exists()
      and k2.taken == [], kind)

# N2
wrong = dict(receipts)
wrong[20261007] = sha(b'not the receipt')
kind, done, j3, k3 = attempt(src, wrong, 'N2')
check('N2 wrong receipt refused before joint.json', kind != 'ok' and not (work / 'N2' / 'joint.json').exists()
      and k3.taken == [], kind)

# N3
(work / 'N3').mkdir()
kind, done, j4, k4 = attempt(src, receipts, 'N3')
check('N3 existing new folder refused', kind.startswith('Refused') and not any((work / 'N3').iterdir()), kind)

bad_ = [n for n, ok in results if not ok]
print('t1_rejoin2 sha256 %s | checks %d | failed %d' % (sys.argv[1], len(results), len(bad_)))
print('RESULT:', 'PASS' if not bad_ else 'FAIL')
sys.exit(1 if bad_ else 0)
