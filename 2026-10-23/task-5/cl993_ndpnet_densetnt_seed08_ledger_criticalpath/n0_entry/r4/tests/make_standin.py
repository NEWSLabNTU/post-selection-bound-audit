"""Build the local stand-in job folder for the r3/r4 comparison. Usage: python -B make_standin.py <new job dir>

  entry/    the real four helper files of the main ledgers (prep133/sources.tar), digests asserted
  sources/  the stand-in DenseTNT modules; google/ the stand-in protobuf (on PYTHONPATH)
  native/   the real window table with four windows given synthetic payloads (ids, rosters and counts stay real)
  r3/, r4/  the real entries and checks with one constant replaced: the digest of the window table
"""
import gzip, hashlib, json, shutil, sys, tarfile
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
N0 = HERE.parents[1]
T5 = N0.parents[1]
PREP = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/prep133/sources.tar'
WIN = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'
REAL_SHA = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
ENTRY = {'shared_actions.py': '36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a',
         'registered_pool.py': '220140f68e0d6c9dc9618ba8f63e5de3ba405df27945fce26118634e37b6a04a',
         'womd_roster.py': 'b46d21d9cb7b74051b8b768170430544a74023842fb31643733f164baa663761',
         'scenario_descriptor_set.pb': '3b305b7c8d28dfa5ee60618d7cd48c5c91aeb5c242f633ef50392776c5bf309a'}
SAMPLE = ['1008b7b63e2d60', '10e34d551cfc8165', '9c10a3c573edb571', '79d580e6a11a1322']


def sha(b):
    return hashlib.sha256(b).hexdigest()


job = Path(sys.argv[1]).resolve()
job.mkdir(parents=True, exist_ok=False)
for d in ('entry', 'sources/densetnt/formal', 'native/payloads', 'r3', 'r4'):
    (job / d).mkdir(parents=True)
with tarfile.open(PREP) as t:
    for name, want in ENTRY.items():
        b = t.extractfile(f'entry/{name}').read()
        assert sha(b) == want, name
        (job / 'entry' / name).write_bytes(b)
for p in (HERE / 'standin_src/densetnt_formal').glob('*.py'):
    shutil.copyfile(p, job / 'sources/densetnt/formal' / p.name)
shutil.copytree(HERE / 'standin_src/google', job / 'pylib/google')
raw = WIN.read_bytes()
assert sha(raw) == REAL_SHA
rows = [json.loads(x) for x in raw.decode().splitlines()]
rng = np.random.default_rng(20261213)
for r in rows:
    if r['window_id'] not in SAMPLE:
        continue
    tracks = []
    for k, actor in enumerate(r['roster'] + r['outside']):
        x0, y0 = rng.uniform(-8000, 8000, 2) if k == 0 else (tracks[0]['states'][20]['center_x'], tracks[0]['states'][20]['center_y']) + rng.uniform(-60, 60, 2)
        v = rng.uniform(-12, 12, 2)
        ok = np.ones(21, bool) if k == 0 else rng.random(21) < 0.85
        if k:
            ok[20] = True
        tracks.append(dict(id=actor, type=int(rng.integers(1, 4)), states=[dict(
            center_x=float(x0 + v[0] * 0.1 * (j - 20)), center_y=float(y0 + v[1] * 0.1 * (j - 20)), length=float(4 + k % 3), width=2.0,
            heading=float(np.arctan2(v[1], v[0])), velocity_x=float(v[0]), velocity_y=float(v[1]), valid=bool(ok[j])) for j in range(21)]))
    body = json.dumps(dict(tracks=tracks, map=rng.uniform(-50, 50, (40, 7)).tolist())).encode()
    r['payload_sha256'] = sha(body)
    (job / 'native' / r['payload']).write_bytes(gzip.compress(body, mtime=0))
table = ('\n'.join(json.dumps(r) for r in rows) + '\n').encode()
(job / 'native/windows.jsonl').write_bytes(table)
(job / 'sample.txt').write_bytes(('\n'.join(SAMPLE) + '\n').encode())
for folder, files in (('r3', ['n0_ledger_r3.py']), ('r4', ['n0_ledger_r4.py', 'n0_checks_r5.py', 'n0_marker_readback_r2.py', 'n0_landed_check_r3.py'])):
    for name in files:
        b = (N0 / name).read_bytes()
        if name.startswith('n0_ledger'):
            assert b.count(REAL_SHA.encode()) == 1
            b = b.replace(REAL_SHA.encode(), sha(table).encode())
        (job / folder / name).write_bytes(b)
        print('COPY', folder, name, 'original', sha((N0 / name).read_bytes()), 'stand-in', sha(b))
print('TABLE rows', len(rows), 'stand-in sha256', sha(table), 'sample', SAMPLE)
